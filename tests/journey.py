from pathlib import Path
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
base='http://127.0.0.1:8765'
with sync_playwright() as api:
 browser=api.chromium.launch(executable_path=__import__('os').getenv('CHROME'),args=['--no-sandbox'])
 page=browser.new_page(reduced_motion='reduce')
 page.set_default_timeout(3500)
 errors=[]; page.on("pageerror",lambda e:errors.append(str(e)))
 page.route('https://**/*',lambda route:route.abort())
 for w in [390,1366]:
  page.set_viewport_size(dict(width=w,height=820))
  for path in Path('dist').rglob('index.html'):
   url='/'+str(path.relative_to('dist'))[:-10]
   page.goto(base+url)
   assert page.locator("h1").first.bounding_box()["y"]>80,url
   assert not page.evaluate('document.documentElement.scrollWidth > innerWidth'),url
   if url in ['/','/pricing/','/booking/']:
    page.wait_for_timeout(350)
    if url=="/": print("Home load ms",page.evaluate("performance.getEntriesByType('navigation')[0].loadEventEnd"))
    page.screenshot(path='/tmp/'+(url.strip('/') or 'home')+str(w)+'.png')
   for href in page.locator('a[href^="/"]').evaluate_all('a=>a.map(x=>x.pathname)'):
    dest=Path('dist'+href)
    assert dest.is_file() or (dest/'index.html').exists(),href
  page.goto(base+'/pricing/')
  page.fill('#search','iphone battery')
  assert page.locator('tbody tr:visible').count()==1
  page.fill('#search','nothingxyz')
  assert 'No listed' in page.inner_text('#results')
  for path in ['/booking/','/quote/','/']:
   page.goto(base+path)
   for key in ['phone','battery']:
    page.locator('label:has(input[value="'+key+'"])').first.click()
   page.fill('#visit','Saturday 11 am')
   page.fill('#f-model','Samsung A14')
   page.select_option('#quality',index=2)
   page.click('[data-next]')
   msg=unquote(page.locator('[data-send]').get_attribute('href'))
   assert 'Saturday 11 am' in msg and 'Premium aftermarket' in msg and 'Samsung A14' in msg,msg
  print('pass',w)
  page.goto(base+'/services/phone-software-unlocking/')
  page.evaluate("""document.addEventListener('click', e=>{if(e.target.closest('a'))e.preventDefault()},true)""")
  page.select_option('#b-service',value='bootloop-repair')
  page.select_option('#b-brand',index=1)
  page.fill('#b-model','Galaxy A14')
  page.fill('#b-problem','The phone keeps restarting during boot.')
  page.fill('#b-contact','8687200146')
  page.locator('#b-owner').evaluate('e=>e.click()')
  page.click('#software-booking [data-send]')
  assert 'Galaxy A14' in unquote(page.locator('[data-fallback]').get_attribute('href'))
  assert not errors,errors
  print("Software form passed")
