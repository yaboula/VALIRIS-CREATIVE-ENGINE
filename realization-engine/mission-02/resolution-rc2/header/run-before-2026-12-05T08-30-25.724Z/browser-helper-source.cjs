/* Local authored-app observation. Owns the server and browser across every outcome. */
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { chromium } = require('playwright');
const missionRoot = path.resolve(__dirname, '..');
const types = {'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml','.png':'image/png','.webm':'video/webm','.txt':'text/plain; charset=utf-8'};

function resolveBrowser(env = process.env) {
  const source = env.BROWSER_EXECUTABLE ? 'BROWSER_EXECUTABLE' : env.VALIRIS_BROWSER_PATH ? 'VALIRIS_BROWSER_PATH' : 'playwright-managed';
  const requested = source === 'playwright-managed' ? chromium.executablePath() : env[source];
  return {
    source,
    requested,
    executablePath: path.resolve(requested),
    ignoredLegacyAlias: source === 'BROWSER_EXECUTABLE' && Boolean(env.VALIRIS_BROWSER_PATH),
    playwrightBrowsersPath: env.PLAYWRIGHT_BROWSERS_PATH || null,
    headless: true,
    fallbackOnLaunchFailure: false
  };
}

function observationOutput(name) {
  return path.join(path.resolve(process.env.VALIRIS_EVIDENCE_ROOT || path.join(missionRoot, 'resolution-rc2/instruments/runs')), String(name).replace(/[^a-zA-Z0-9_-]/g, '-'));
}

function staticHandler(root) {
  return (req, res) => {
    try {
      const pathname = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
      let filename = path.resolve(root, '.' + pathname);
      if (filename !== root && !filename.startsWith(root + path.sep)) throw new Error('outside');
      if (fs.statSync(filename).isDirectory()) filename = path.join(filename, 'index.html');
      const body = fs.readFileSync(filename);
      res.writeHead(200, {'Content-Type': types[path.extname(filename)] || 'application/octet-stream', 'Cache-Control':'no-store'});
      res.end(body);
    } catch { res.writeHead(404, {'Content-Type':'text/plain'}); res.end('Not found'); }
  };
}

async function closeServer(server) {
  if (!server?.listening) return;
  await new Promise((resolve, reject) => {
    server.close(error => error ? reject(error) : resolve());
    // Close keep-alive and active connections so a failed observation cannot retain the port.
    server.closeAllConnections();
  });
}

async function observe(run, options = {}) {
  const root = path.resolve(options.root || missionRoot);
  const runtime = {
    node: process.version,
    playwright: require('playwright/package.json').version,
    launch: resolveBrowser(),
    browser: null
  };
  const report = {
    schemaVersion: 1,
    kind: 'local-browser-observation',
    label: options.label || path.basename(process.argv[1] || 'observation'),
    startedAt: new Date().toISOString(),
    stage: 'server-start',
    status: 'starting',
    observationStarted: false,
    root,
    runtime,
    helperSha256: crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex'),
    cleanup: {browser: 'not-created', server: 'not-created', errors: []}
  };
  const server = http.createServer(options.requestHandler || staticHandler(root));
  let browser, value, failure;
  try {
    await new Promise((resolve, reject) => {
      server.once('error', reject);
      server.listen(0, '127.0.0.1', () => { server.off('error', reject); resolve(); });
    });
    report.baseURL = `http://127.0.0.1:${server.address().port}`;
    report.cleanup.server = 'open';
    report.stage = 'browser-launch';
    console.log(JSON.stringify({event:'valiris-browser-launch', label:report.label, ...runtime}));
    browser = await chromium.launch({headless:true, executablePath:runtime.launch.executablePath});
    report.cleanup.browser = 'open';
    runtime.browser = browser.version();
    report.stage = 'observation';
    report.observationStarted = true;
    value = await run({browser, baseURL:report.baseURL, root, version:runtime.browser, runtime});
    // A completed callback is not an assertion that its own scenarios passed.
    report.status = 'completed';
    report.scope = 'Observation callback completed; application assertions are recorded by its runner.';
  } catch (error) {
    failure = error;
    report.status = 'failed';
    report.failure = {name:error.name || 'Error', message:error.message || String(error), stage:report.stage};
    report.scope = report.observationStarted
      ? 'Observation started and may be partial; no complete application result is implied.'
      : 'Observation did not start; no application scenario or assertion ran.';
  } finally {
    // Separate cleanup attempts: a browser-close failure must never skip server closure.
    if (browser) {
      try { await browser.close(); report.cleanup.browser = 'closed'; }
      catch (error) { report.cleanup.browser = 'failed'; report.cleanup.errors.push({resource:'browser', message:error.message}); }
    }
    try { await closeServer(server); report.cleanup.server = 'closed'; }
    catch (error) { report.cleanup.server = 'failed'; report.cleanup.errors.push({resource:'server', message:error.message}); }
    report.cleanup.serverListening = server.listening;
    report.finishedAt = new Date().toISOString();
    if (report.cleanup.errors.length) {
      report.status = 'failed';
      failure ||= new Error('Observation resource cleanup failed');
    }
    if (options.lifecyclePath) {
      try {
        fs.mkdirSync(path.dirname(options.lifecyclePath), {recursive:true});
        fs.writeFileSync(options.lifecyclePath, JSON.stringify(report, null, 2) + '\n', {flag:'wx'});
      } catch (error) {
        report.status = 'failed';
        report.lifecycleWriteFailure = error.message;
        failure ||= error;
      }
    }
    (failure ? console.error : console.log)(JSON.stringify({event:'valiris-observation-result', ...report}));
  }
  if (failure) { failure.observation = report; throw failure; }
  return value;
}

module.exports = {observe, missionRoot, resolveBrowser, observationOutput};
