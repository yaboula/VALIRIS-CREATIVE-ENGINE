const Module = require('node:module');
const original = Module._load;
Module._load = function(request, parent, isMain) {
  if (request === 'playwright') return { chromium: { launch: async function(options) {
    console.log(JSON.stringify({kind:'audit-injected-browser-failure', configuredBrowser:process.env.BROWSER_EXECUTABLE, actualLaunchOptions:options, activeServers:process._getActiveHandles().filter(h => h.constructor.name === 'Server').map(h => h.address())}));
    throw new Error('AUDIT_INJECTED_LAUNCH_FAILURE');
  } } };
  return original.apply(this, arguments);
};
