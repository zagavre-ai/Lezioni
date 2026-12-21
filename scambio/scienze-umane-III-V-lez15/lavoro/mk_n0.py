import sys,subprocess
sys.argv=['x']
exec(open('scenes.py').read().split("if __name__=='__main__':")[0])
import anim
h,d=cover(anim=False)
extra='<div style="position:absolute;left:1428px;top:148px;width:412px;height:309px;background:#e9edf4;box-shadow:0 14px 34px rgba(60,70,90,.35)"></div><div style="position:absolute;left:1428px;top:457px;width:412px;height:84px;background:#FFE600;font-weight:700;font-size:27px;line-height:1.2;padding:10px 16px;display:flex;flex-direction:column;justify-content:center"><span>Giorgio Mazzotti</span><span style="font-weight:500">Prof. di Scienze umane</span></div><div style="position:absolute;left:96px;right:96px;top:1020px;font-weight:700;font-size:26px;color:#5A6B8A;display:flex;justify-content:space-between"><span></span></div>'
page=f"<!doctype html><meta charset=utf-8><style>{anim.CSS}</style><body><div class=abs style='inset:0'>{h}</div>{extra}"
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.set_content(page);pg.evaluate("document.fonts.ready");pg.add_script_tag(content=anim.JS);pg.evaluate("t=>draw(t)",99);pg.screenshot(path='cover_static.png')
