from playwright.sync_api import sync_playwright
EXE='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'
def lancia(p): return p.chromium.launch(executable_path=EXE,args=['--no-sandbox'])
