# VALIRIS Realization Engine — continuidad de RC2 recuperada

**Documentación nueva de recuperación, 5 de diciembre de 2026.** La candidata fuente original se recuperó íntegra y volvió a comprobarse. Los archivos de aplicación, instrumentos, orientación y conocimiento conservan sus bytes originales. Este directorio reúne la continuidad actual y una selección de evidencia para el cierre independiente.

## Identidad y estado

| Elemento | Identidad |
|---|---|
| Base obligatoria RC1 | `0d09e2304643aa68a915efd847db874b6105bddd` |
| Commit fuente RC2 original recuperado | `1e4ca6a85953f81e9f392e3cadf8a293d7acfed7` |
| Árbol fuente RC2 original | `49ade3105e04833af7fa31660dd05f4e19faa45c` |
| Commit original de entrega y recibos | `14495ea87bbc5a4b3f72fafc2b7c4f974b6ebeef` |
| Árbol original de entrega | `1ae4a9f0245408ff53a9f41eeb5f6f1740f613c9` |
| Revisión de publicación del árbol fuente | `0ce24e52b3db0aeadeb46c0ad795f4a844b023dd` |
| Revisión de publicación del árbol de entrega | `b1701dcc9f62a1cca6eddfc4c40550711d9d9a91` |
| Revisión final de recuperación y evidencia | La revisión Git que contiene este expediente; SHA, hash del ZIP y comprobación final en el [recibo externo de publicación](https://drive.google.com/file/d/1jwZ-biCwE0zwZ4aNw9h5vGDmr9mjZv92/view?usp=drivesdk). |
| Rama autorizada | `realization/rc2-audit-resolution` |

Los dos commits históricos se restauraron desde Drive en un repositorio nuevo, sin objetos alternativos ni dependencia del entorno histórico. Se verificaron sus padres, árboles completos y `git fsck`. [Recibo de restauración independiente](integrity/independent-drive-restoration.json).

La lectura independiente desde GitHub verificó **1.501/1.501 entradas** de la publicación de fuente, con árbol exacto `49ade3105e04833af7fa31660dd05f4e19faa45c`, y **1.557/1.557 entradas** de la entrega, con árbol exacto `1ae4a9f0245408ff53a9f41eeb5f6f1740f613c9`. El clon no restauró objetos desde Drive ni desde el repositorio histórico. Los tres ZIP originales se reensamblaron desde las partes descargadas de GitHub y conservaron sus hashes y CRC. [Fuente](integrity/independent-github-source-readback.json) · [Entrega y distribuciones](integrity/independent-github-delivery-readback.json). El mapa de artefactos registra estas comprobaciones y enlaza el recibo externo de publicación final.

Desde ese clon se recuperaron también los **dos commits históricos exactos** mediante el pack de objetos publicado, con `git fsck` satisfactorio y sin modificar referencias, HEAD ni archivos de trabajo. Los paquetes completos de nuevas evidencias, los dos ZIP de recuperación, los recibos originales y M3 pasaron la lectura GitHub por hash y CRC. [Restauración de commits](integrity/original-git-restoration-tool-receipt.json) · [Transporte y archivos completos](integrity/independent-github-transport-readback.json).

El [bundle fuente histórico](integrity/independent-github-bundle-readback.json) también se recuperó desde sus 13 nuevas partes de transporte en GitHub: 103.678.945 bytes, SHA-256 original `82d2cef4b4f358c24fd0f27b4a00b5464b5d6987f9d8479137e9fa3237806c83` y `git bundle verify` satisfactorio. Conserva su requisito RC1 y la identidad fuente original.

La identidad de un árbol y la de un commit son distintas. Una revisión nueva que publica los mismos archivos no adquiere por ello el SHA del commit histórico. El commit final, el hash del expediente distribuido y la lectura remota final se consultan en el [recibo externo de publicación](https://drive.google.com/file/d/1jwZ-biCwE0zwZ4aNw9h5vGDmr9mjZv92/view?usp=drivesdk), cuya ubicación estable evita exigir a este documento el hash de su propio commit o ZIP.

La [lectura de referencias protegidas](integrity/protected-refs-readback.json) comprobó intactas `main`, `realization/mission-01`, `realization/mission-02` y `audit/independent-rc1-2026-12-03`. La publicación de recuperación utiliza la rama independiente autorizada.

## Empezar a utilizar la colección

Descargar el [paquete operativo original verificado](https://drive.google.com/file/d/1RtLbnx1H3cvKGuvOsstrA7NE2-eDElNW/view?usp=drivesdk), extraerlo en una carpeta nueva fuera del repositorio VALIRIS original y abrir esa carpeta como raíz de trabajo. Seguir su `START.md`: la raíz distribuida contiene orientación Realization y las cinco entradas `.agents/skills/`, junto con su soporte local completo. Conservar todo el paquete; una carpeta de skill aislada no contiene todas sus dependencias documentales.

Leer `AGENTS.md` en esa raíz y `realization-engine/mission-02/README.md`. La colección ofrece cinco especializaciones: realización visual y material; interacción y acceso; movimiento y medios temporales; ingeniería de realización; diagnóstico y perfeccionamiento. Elegir la pertinente al objeto concreto, manteniendo el encargo y sus evidencias en el mismo contexto activo. No hay una secuencia obligatoria de cinco etapas ni se acredita selección nativa automática por el anfitrión.

Desde la raíz del paquete operativo:

```bash
python3 realization-engine/mission-02/scripts/verify_distribution.py .
python3 realization-engine/mission-02/scripts/validate.py --no-preservation
python3 realization-engine/mission-02/scripts/catalog.py
```

Son comprobaciones de distribución y estructura. La nueva evidencia de ejecución se encuentra en este expediente, no en resultados históricos reinterpretados.

Para observar las aplicaciones de ejemplo, desde `realization-engine/mission-02/` servir la carpeta localmente:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Abrir `http://127.0.0.1:8000/cases/claros/` o `http://127.0.0.1:8000/cases/pulso/`. Claros guarda en el navegador y origen usados, incluido el puerto; descargar la escritura permite conservar una copia externa. El paquete no configura una cuenta ni sincronización remota.

Si se trabaja desde el repositorio completo, comenzar por [la orientación Realization original](../AGENTS.md) y [su orientación común](../shared/orientation.md). Creative, Misión 1, RC1, las auditorías y la arquitectura de cinco especializaciones conservan su identidad.

## Entradas del expediente reducido

| Documento | Uso |
|---|---|
| [Informe al propietario](OWNER_REPORT.md) | Resultado, entrega, persistencia y límites en una lectura breve. |
| [Cierre para el auditor](AUDITOR_CLOSURE.md) | Cinco hallazgos, evidencia decisiva y comandos originales de reproducción. |
| [Procedencia](PROVENANCE.json) | Clasificación e identidad de los 1.501 archivos fuente y las 56 adiciones de entrega. |
| [Conciliación exacta](integrity/reconciliation.json) | Copia íntegra del contraste de los paquetes recuperados y las ausencias resueltas. |
| [Selección de evidencia](EVIDENCE_SELECTION.json) | Rutas, tamaños y SHA-256 de los archivos seleccionados sin alterar sus bytes. |
| [Mapa de artefactos](ARTIFACTS.json) | Originales, partes verificables, nuevas evidencias completas y enlaces Drive observados. |
| [Omisiones deliberadas](OMISSIONS.md) | Qué queda fuera de esta selección y dónde sigue conservado. |
| [Restaurar Git original](RESTORE_ORIGINAL_GIT.md) | Recuperar los commits históricos exactos desde el clon completo o desde los respaldos independientes de Drive. |
| [Transporte en GitHub](../recovery-rc2-transport/README.md) | Reensamblar el bundle y los paquetes completos de evidencia con sus manifiestos publicados. |

Comprobar la selección desde este directorio:

```bash
python3 tools/verify_evidence.py
sha256sum -c SHA256SUMS.txt
```

El primer verificador comprueba bytes y rutas de la selección de evidencia. `DOSSIER_MANIFEST.json` y `SHA256SUMS.txt` cubren los documentos y evidencias del expediente completo, con sus exclusiones propias explícitas. Estas comprobaciones no vuelven a ejecutar las aplicaciones ni convierten los resultados en un dictamen independiente. Las copias bajo `original-source/` permiten leer las fuentes decisivas y cotejar su identidad; los comandos del auditor usan sus rutas originales dentro del clone completo.

La distribución operativa, desarrollo y cierre originales se reensamblaron exclusivamente desde objetos del repositorio restaurado de Drive. Sus SHA-256 y CRC coinciden; la revalidación registró 597 comprobaciones operativas, 1.357 de desarrollo y 2.445 de cierre. No se recompiló ni regeneró el ZIP operativo. [Lectura de distribuciones](integrity/distribution-readback.json) · [Perfiles](integrity/original-profiles-reverification.json) · [Cierre original](integrity/original-closure-reverification.json).

## Continuar sin perder el contexto

La recuperación pasó de 19 modificaciones y 308 adiciones exactas a la totalidad del árbol fuente: 950 archivos RC1 intactos, 21 modificados y 530 nuevos, sin eliminaciones. Los dos documentos antes pendientes se recuperaron exactamente. Se reconstruyeron **cero archivos originales** y no quedan ausencias en los inventarios comprobados. [Procedencia](PROVENANCE.json).

Las nuevas baterías verifican los cinco hallazgos y regresiones pertinentes. El acto pendiente de cierre es el juicio del auditor sobre esta candidata y esta evidencia. Si aparece una regresión concreta, registrar la revisión y el episodio antes de intervenir; conservar originales y evidencias nuevas en destinos verificados durante la continuación.

La [carpeta de recuperación autorizada](https://drive.google.com/drive/folders/1nmkbiHE3dU6bUtuo0KDI0JI5WJk6x17r) contiene los respaldos. Sus permisos no se cambiaron. Los enlaces no conceden acceso a terceros por sí mismos.
