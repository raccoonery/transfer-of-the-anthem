from playwright.sync_api import sync_playwright,expect
from pathlib import Path
p=Path(__file__).resolve().parent
with sync_playwright() as W:
    b=W.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--mute-audio'],headless=True)
    pg=b.new_page(viewport={'width':1100,'height':850});er=[];pg.on('pageerror',lambda e: er.append(str(e))); req=[];pg.on('request',lambda r:req.append(r.url[:16]))
    pg.goto((p/'index.html').as_uri());assert pg.locator('.piece.anthem').count()==1 and pg.locator('.piece').count()==4;assert pg.locator('#drawer li').count()==12
    pg.screenshot(path=str(p/'single.jpg'),quality=86);pg.locator('#toggle').click();expect(pg.locator('#number')).to_contain_text('plural');assert pg.locator('.tape').all_text_contents()==['chrysanthemums','chrysanthemums'];assert pg.locator('.tape').nth(1).locator('.anthem').count()==1
    pg.locator('#play').click();pg.wait_for_function('document.querySelector(".piece.on")!==null');expect(pg.locator('#report')).to_contain_text('Second cut',timeout=8500);expect(pg.locator('#report')).to_have_text('The needle is up.',timeout=7500)
    pg.locator('#play').click();pg.locator('#play').click();expect(pg.locator('#report')).to_have_text('The needle is up.');pg.set_viewport_size({'width':390,'height':844});pg.locator('#toggle').click();pg.wait_for_timeout(450);pg.screenshot(path=str(p/'double-mobile.jpg'),quality=87,full_page=True);pg.locator('summary').click();assert pg.evaluate('document.documentElement.scrollWidth===innerWidth');assert not er,er;assert not any(s.startswith(('http:','https:')) for s in req),req
    print('Two cuts, two registers, 12 census groups. End, interrupt, phone width, file:// and no external requests: passed.');b.close()
