# Encargo 09: activar «Entrar con Google»

El cambio usa el cliente Supabase del sitio, el SDK ya incluido en el
repositorio y la sesión persistente `gr-auth`. El flujo web vuelve a Mi cuenta
con PKCE. No cambia el proyecto ni requiere migraciones.

## Comprobación y puesta en marcha

En la revisión de la rama, el endpoint público de ajustes devolvió Google y
Email habilitados y el inicio de autorización devolvió una redirección HTTP 302
a Google con el callback de Supabase de abajo. No se entró a Google ni se
cambió el panel. Todavía falta comprobar la lista de URLs del proyecto y
completar un inicio de sesión con una cuenta de prueba autorizada.

1. En Google Cloud Console, crea o reutiliza un cliente OAuth del tipo
   **Aplicación web**. Completa la pantalla de consentimiento para Granja
   Rentable y revisa qué cuentas pueden autorizar el acceso si la app sigue en
   fase de pruebas. En **URIs de redirección autorizados** añade exactamente
   `https://apdcgizpgguhmbgzsymx.supabase.co/auth/v1/callback`.
   No pongas la URL del sitio en ese campo: primero regresa a Supabase.
2. En el proyecto ya usado por la web, **Authentication → Providers → Google**,
   configura el ID y el secreto de ese cliente directamente en el panel y
   habilita el proveedor. No pegues el secreto en el repositorio ni en el chat.
   Deja habilitado **Email** y no cambies sus opciones.
3. En **Authentication → URL Configuration**, comprueba que **Site URL** sea
   `https://granjarentable.com`. Conserva las redirecciones ya aprobadas y añade,
   si falta, `https://granjarentable.com/cuenta.html` a **Redirect URLs**.
   La URL de pruebas que ya documenta el proyecto es
   `http://127.0.0.1:8765/cuenta.html`; úsala solo en un entorno autorizado
   de pruebas y no abras comodines ni previews públicos.

## Prueba de aceptación cuando esté autorizado

- Desde Mi cuenta sin sesión, pulsa **Entrar con Google**; comprueba el
  consentimiento y la vuelta a `/cuenta.html`, sin un código visible al
  terminar. Recarga, cierra y vuelve a abrir la pestaña en el mismo perfil del
  navegador. La cuenta debe seguir conectada. Comprueba también
  **Cerrar sesión** desde el encabezado o **Salir** en Mi cuenta.
- Cancela en el proveedor y comprueba que se puede volver a intentar y entrar
  por correo. Con una cuenta de prueba existente, comprueba el correo y la
  contraseña desde Mi cuenta y desde Regístrate → **Entrar**. Prueba los
  enlaces del formulario compartido en el mismo navegador que los solicitó.
  El formulario histórico de Regístrate conserva su confirmación por correo;
  si vuelve a Mi cuenta con un enlace de alta antiguo, el SDK lo consume
  antes de volver al modo PKCE.
- No actives el proveedor ni crees usuarios de producción solo para hacer
  la prueba de esta rama. Un resultado local con respuestas simuladas no
  sustituye la vuelta desde Google con una cuenta de prueba real.

Referencias: [Login con Google (Supabase)](https://supabase.com/docs/guides/auth/social-sign-in/auth-google)
y [URLs de redirección (Supabase)](https://supabase.com/docs/guides/auth/redirect-urls).
