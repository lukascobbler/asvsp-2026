# Web application

## Usage in clients

- The web application is accessed through the web browser.

## Internals

- Built in React, served by Nginx.
- Nginx doesn't allow arbitrary forwarding, only `/api` to the backend, everything else is forwarded to the static page serving (`index.html`).