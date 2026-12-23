# mazuh.com

My personal website. The HTML and CSS live in `docs/`.

## Local preview

On macOS, you need Make (included in the Xcode Command Line Tools) and Python 3.7 or newer.

Run `make serve` from the repository root and open <http://127.0.0.1:8000> on your Mac.

## iPad preview

1. Connect the Mac and iPad to the same trusted Wi-Fi network.
2. Run `make ipad` on the Mac. To prevent idle sleep during the preview, run `caffeinate -i make ipad` instead.
3. Open the printed Bonjour URL in Safari on the iPad. If it fails, try the Network URL.

Use this mode only on trusted networks. It listens on all IPv4 interfaces, so anyone who can reach the Mac on port 8000 can read the site without a password.

If neither address works, check that the Mac is awake, the firewall allows incoming connections to Python, and the Wi-Fi network allows devices to communicate. Guest networks often isolate devices.

For either preview, save your changes and reload the page. Press Ctrl+C in Terminal to stop the server.
