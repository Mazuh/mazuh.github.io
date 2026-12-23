.PHONY: serve ipad build check

serve:
	@python3 -m http.server 8000 --bind 127.0.0.1 --directory docs

ipad:
	@host=$$(scutil --get LocalHostName); \
	wifi=$$(networksetup -listallhardwareports | awk '/Hardware Port: Wi-Fi/ { getline; print $$2 }'); \
	ip=$$(ipconfig getifaddr "$$wifi" 2>/dev/null); \
	echo "Serving mazuh.com locally"; \
	echo; \
	echo "Local:   http://localhost:8000"; \
	echo "Bonjour: http://$$host.local:8000"; \
	if [ -n "$$ip" ]; then echo "Network: http://$$ip:8000"; fi; \
	echo; \
	echo "Press Ctrl+C to stop."
	@python3 -m http.server 8000 --bind 0.0.0.0 --directory docs

build:
	@python3 build.py

check:
	@python3 -B check.py
