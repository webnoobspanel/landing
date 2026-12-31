# WebNoobs

Open-source software for people who run hosting. Self-hosted, no license fee.

- [WNHMS](https://github.com/webnoobspanel/wnhms), the WebNoobs Hosting Management System: billing, invoicing, support and provisioning
- [panel](https://github.com/webnoobspanel/panel): control panel for domains, mail, databases and files

**Status:** Under active development. Not production-ready: for development, testing and evaluation only.

## Landing page

Static files with no build step: `index.html`, `whmcs-alternative/`, `style.css`, self-hosted fonts,
`robots.txt`, `sitemap.xml`, `llms.txt` and `_headers` (response headers for Cloudflare).

To view it locally: `python -m http.server` in this folder (paths are absolute, so opening the
file directly loses the styles). Update `lastmod` in `sitemap.xml` when a page changes.

`python check.py` checks that every page carries the development status notice and makes no
readiness claim, that the structured data parses and that local links resolve; `--external`
also requests every outside link. CI runs it on each push and once a week.

## Links

- Website: https://webnoobs.com
- GitHub: https://github.com/webnoobspanel

## License

This repo only contains the landing page. The software lives in the two repositories above.
