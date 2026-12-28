import json, time, urllib.request, urllib.error

def request(path, data=None, method=None):
    req=urllib.request.Request("http://127.0.0.1:4444"+path,
        None if data is None else json.dumps(data).encode(),
        {"Content-Type":"application/json"},method=method)
    try:
        with urllib.request.urlopen(req,timeout=45) as reply:
            return json.load(reply)["value"]
    except urllib.error.HTTPError as err:
        print(err.read().decode())
        raise

session=request("/session",{"capabilities":{"alwaysMatch":{"browserName":"safari"}}})
print(session["capabilities"],flush=True)
root="/session/"+session["sessionId"]
def js(script):
    return request(root+"/execute/sync",{"script":script,"args":[]})
def until(expr):
    for i in range(50):
        if js("return !!("+expr+")"): return
        time.sleep(.2)
    raise AssertionError(expr)
def click(selector):
    until(f'document.querySelector("{selector}")')
    js(f'document.querySelector("{selector}").click()')
    time.sleep(.3)
try:
    request(root+"/url",{"url":"http://127.0.0.1:8091/"})
    until("document.querySelector('.workCard .mini69 canvas')")
    print(js("return navigator.userAgent"),flush=True)
    for width in (1280, 820, 480):
        request(root+"/window/rect",{"width":width,"height":800})
        time.sleep(.6)
        print(js("return [innerWidth, innerHeight, document.documentElement.scrollWidth]"),flush=True)
        assert js("return document.documentElement.scrollWidth<=innerWidth+1")
        click(".workCard .settings58")
        until("document.querySelector('.costs85[open]')")
        assert js("return document.querySelector('.workCard .quick642 input').inputMode==='text'")
        click(".workCard .costs85 summary")
        click(".workCard .choice642 button:last-child")
        until("document.querySelector('.workCard .ladder103')")
        assert js("return !document.querySelector('dialog[open]') && document.querySelectorAll('.ladder103 input').length===5")
        click(".workCard .choice642 button:last-child")
        click(".workCard .tileTools button:last-child")
        click(".advanced103")
        until("document.querySelector('dialog.gridEditor[open]')")
        assert js("return getComputedStyle(document.documentElement).overflowY === 'hidden'")
        click("dialog.gridEditor[open] .close69")
        click(".workCard .tileTools button:first-of-type")
        until("document.querySelector('.confirm85[open]')")
        click(".confirm85 .choices85 button:first-child")
        click(".head69 .headerRight button:first-of-type")
        until("document.querySelector('.inbox93[open] article')")
        click(".inbox93 .inboxHead93 button:last-child")
        assert js("return !!document.querySelector('.workCard')")
        assert js("return document.querySelector('.walletBar').innerText.includes('PnL')")
        click(".walletBar")
        assert js("return document.querySelectorAll('.walletItem69 summary .open93').length===2")
        assert js("return !!document.querySelector('.walletTotal69:last-child') && !document.querySelector('.walletSheet section > button,.walletSheet section > label,.walletSheet section > p')")
        click(".walletSheet [aria-label=Hide]")
        assert js("return document.querySelector('.walletTotal69 .open93').innerText.includes('••••')")
        click(".walletSheet [aria-label=Hide]")
        click(".walletSheet[open] [aria-label=Close]")
        click(".head69 .headerRight button:nth-of-type(2)")
        assert js("return !document.querySelector('dialog[open]')")
        js("window.scrollTo(0,document.body.scrollHeight)")
        time.sleep(.3)
        assert js("return scrollY>0")
        js("window.scrollTo(0,0)")
    click(".bottom58 button:nth-child(3)")
    until("document.querySelector('.net92 strong')")
    assert js("return document.querySelector('.net92 strong').innerText.includes('USDT')")
    click(".bottom58 button:nth-child(2)")
    until("document.querySelector('.scroll43')")
    assert js("const e=document.querySelector('.scroll43');return e.scrollHeight<=e.clientHeight+1")
    assert js("return getComputedStyle(document.querySelector('.rank65 .gain')).fontFamily.includes('Manrope')")
    until("[...document.fonts].some(f=>f.family.includes('Manrope') && f.status==='loaded')")
    click(".routes92 button:last-child")
    assert js("const a=[...document.querySelectorAll('.rank65 .gain')].map(x=>parseFloat(x.textContent));return a.length>0&&a.every((v,i)=>v>0&&(!i||v<=a[i-1]))")
    print("Safari smoke passed")
finally:
    request(root,method="DELETE")
