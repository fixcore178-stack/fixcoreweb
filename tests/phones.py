from playwright.sync_api import sync_playwright
import os
from urllib.parse import unquote
with sync_playwright() as api:
 browser=api.chromium.launch(executable_path=os.getenv('CHROME'))
 page=browser.new_page(reduced_motion='reduce')
 page.set_default_timeout(4000)
 base='http://127.0.0.1:8765'
 for w in [390,1366,1110,320]:
  page.set_viewport_size({'width':w,'height':850})
  page.goto(base+'/phones/')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(w,page.inner_text('[role=status]'),page.locator('.models a').count())
  if w in (390,1366):
   page.screenshot(path=f'/tmp/phones{w}.jpg')
   for button in page.locator('button[data-brand]').all():
    button.click()
    assert page.locator('[data-group]:visible').count()==(15 if not button.get_attribute('data-brand') else 1)
   page.click('button[data-brand="" ]')
   page.fill('.find input','xyz-no-match')
   assert page.locator('.models a:visible').count()==0
   page.goto(base+'/')
   page.fill('.lookup input','S21 Plus')
   page.click('.lookup button')
   page.locator('.models a:visible').click()
   assert page.input_value('#f-model')=='Samsung Galaxy S21+'
   page.locator('label:has(input[value="battery"])').first.click()
   page.wait_for_selector('#f-model')
   page.click('[data-next]')
   assert 'Samsung Galaxy S21+' in unquote(page.locator('[data-send]').get_attribute('href'))
