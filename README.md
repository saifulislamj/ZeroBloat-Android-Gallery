# ZeroBloat Android Gallery

An ultra-lightweight (**~40 KB APK**), dark-mode, 100% offline Android folder gallery by **SAIF** — built for low-RAM / Android Go phones.

Built with **100% pure Android SDK Java** — zero third-party libraries, zero ads, zero cloud sync, and zero background services.

---

## Features

* **Folder View:** Automatically groups photos into **All Photos**, **Camera**, **WhatsApp Images**, **Screenshots**, **Download**, etc., with thumbnail previews and photo counts.
* **Fast Cached Thumbnails:** Uses `LruCache` (8 MB) + background decoding (`RGB_565`) for smooth scrolling even on 1–2 GB RAM devices.
* **Fullscreen Viewer:** Clean dark viewer with **Prev / Next**, **Share**, and **Delete** (with confirmation).

---

## Build from Source

Requires **JDK** and **Android SDK Build-Tools** (`aapt2`, `d8`, `zipalign`, `apksigner`).

```powershell
powershell -ExecutionPolicy Bypass -File .\build_and_install.ps1
```
