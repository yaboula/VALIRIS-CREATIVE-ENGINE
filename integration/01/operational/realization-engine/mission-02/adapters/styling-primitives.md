# Tailwind, shadcn/ui y Radix: forma propia con contratos operables

Aplicar cuando esas herramientas están en el proyecto o una primitiva reduce trabajo pertinente sin perder la operación concebida. La superficie puede ser exuberante, editorial, sobria, densa o singular: el catálogo no decide el carácter. Base: capítulos aplicados 01/02/03/04 y RE-M01–M07, RE-O02.

## Tailwind CSS: traducir relaciones a un vocabulario

La documentación puntual consultada el 3 de diciembre de 2026 muestra v4.3. Comprobar la generación instalada; la sintaxis de v4 no debe trasplantarse a v3 por omisión. `@theme` relaciona tokens con utilidades; una variable CSS ordinaria puede seguir en `:root` si no necesita utilidad. [Theme variables](https://tailwindcss.com/docs/theme).

```css
@import "tailwindcss";
@theme {
  --color-paper: #eee7d8;
  --color-ink: #292921;
  --color-signal: #8b2f3f;
  --font-editorial: Georgia, serif;
}
:root { --composition-offset: .07em; }
```

Los valores son un ejemplo de lenguaje, no un tema recomendado para todos los encargos. Un token debe conservar una relación que tenga sentido variar junta. No convertir cada número en token ni prohibir ajustes ópticos locales. Diferenciar color expresivo de señal de estado si la operación necesita esa distinción.

Mapear variantes a nombres completos para que el generador encuentre clases:

```tsx
const emphasis = {
  quiet: 'border-ink/30 text-ink bg-paper',
  selected: 'border-ink text-paper bg-ink',
  warning: 'border-signal text-signal bg-paper',
};
// Validar variant antes si procede de datos externos.
return <button className={'border px-4 py-3 ' + emphasis[variant]}>Comparar</button>;
```

Para un valor continuo del instrumento, usar una variable CSS o estilo calculado con validación de dominio; no fabricar nombres `translate-x-${value}`. Fuente heredada: [detección de clases](https://tailwindcss.com/docs/detecting-classes-in-source-files). Comprobar la **construcción de producción** cuando una variante existe en desarrollo y desaparece publicada; revisar fuentes y clases antes de tocar paleta.

La regla de layout sigue perteneciendo a CSS: mínimos intrínsecos, contención, orden, wrapping y geometría no se arreglan con una colección de utilidades más larga. Cuando la expresión con clases oscurece una relación compleja, una regla CSS explícita puede ser más mantenible. La concisión de JSX no acredita calidad del resultado.

## shadcn/ui: leer el código que se incorpora

La [introducción oficial](https://ui.shadcn.com/docs), consultada puntualmente, presenta componentes con capa de código modificable y distribución. Leer el archivo local, imports, configuración de componentes y primitiva efectiva. No inferir firma de Radix si el componente utiliza otra base. Instalar o copiar no acredita accesibilidad de la integración ni actualiza automáticamente modificaciones futuras.

**Receta de adaptación.** Para un selector editorial con elección exclusiva: conservar relación controlada de valor, nombres, teclas y foco de la primitiva; sustituir tipografía, disposición, borde, separación y materialidad según la dirección. Eliminar restricciones de anchura heredadas del ejemplo sólo después de probar contenido real. Para un instrumento espacial con selección múltiple, comprobar si el patrón soporta ese espacio de acción; si no, construir la operación y utilizar primitivas sólo en las partes compatibles.

Mantener procedencia y un diff comprensible de lo cambiado. Cuando se actualice la fuente, comparar comportamiento y contratos antes de incorporar estilos nuevos. Una corrección de foco puede ser pertinente sin adoptar el nuevo aspecto completo. No sustituir la dirección del producto por defaults del generador.

## Radix: conservar props, referencias y elemento real

`asChild` compone comportamiento sobre el hijo; el componente propio debe pasar propiedades y referencia al elemento operable. La guía consultada sigue mostrando `forwardRef`; verificar el patrón compatible con las versiones de React/Radix del proyecto. [Composición de Primitives](https://www.radix-ui.com/primitives/docs/guides/composition).

```tsx
import * as React from 'react';
import * as Dialog from '@radix-ui/react-dialog';

const EditorialButton = React.forwardRef<
  HTMLButtonElement, React.ComponentPropsWithoutRef<'button'>
>(function EditorialButton({ className = '', type = 'button', ...props }, ref) {
  return <button {...props} type={type} ref={ref}
    className={'editorial-button ' + className} />;
});

export function WorkDetails() {
  return <Dialog.Root>
    <Dialog.Trigger asChild><EditorialButton>Examinar obra</EditorialButton></Dialog.Trigger>
    <Dialog.Portal>
      <Dialog.Overlay className="work-overlay" />
      <Dialog.Content className="work-dialog">
        <Dialog.Title>Materia y procedencia</Dialog.Title>
        <Dialog.Description>Datos de la pieza seleccionada.</Dialog.Description>
        <p>Contenido propio del producto.</p>
        <Dialog.Close asChild><EditorialButton>Cerrar ficha</EditorialButton></Dialog.Close>
      </Dialog.Content>
    </Dialog.Portal>
  </Dialog.Root>;
}
```

El ejemplo usa el paquete específico `@radix-ui/react-dialog`; si el proyecto usa el paquete agregado `radix-ui`, mantener sus imports compatibles. No copiar ambos ni asumir que están instalados. Las clases deben desarrollarse dentro del lenguaje artístico elegido; la muestra no impone radios, sombra o centrado.

No sobrescribir inadvertidamente handlers que la primitiva necesita ni anular `preventDefault` sin conocer el contrato. Mantener nombre y `type` adecuados. Si se desmonta el disparador al confirmar una operación, definir retorno a un referente que siga existiendo. La primitiva no sabe cuál continuación mantiene la actividad.

## Capas, salida y observación

Un portal cambia ubicación DOM y contexto de estilos. Revisar variables heredadas, contenedor de portal, apilamiento, recorte, scroll y superficie estrecha. Que el diálogo abra no prueba que se vea completo ni que permita volver. Separar cierre, cancelación y guardado: si el mecanismo aplica cambios en vivo, cerrar no debe fingir reversión.

Examinar apertura con teclado, Tab/Shift+Tab, Escape, retorno, scroll, contenido largo y cambio de selección pertinente. Verificar que la personalización no sustituya un botón por una figura sin operación, ni que el overlay impida una acción que debería seguir disponible. Para una actividad modal compleja, juzgar el contexto interrumpido y acceso necesario; brevedad no es una ley universal.

Los ejemplos son documentados y no se ejecutaron como stacks de Tailwind/shadcn/Radix en la realización nativa. Si el proyecto necesita acreditarlos, instalar/resolver las versiones autorizadas, construir y ejecutar estos recorridos en su componente efectivo. Una primitiva accesible reduce trabajo; no certifica el producto.
