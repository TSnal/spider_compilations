import requests
import execjs
sess = requests.session()

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    # 'Content-Length': '0',
    # 'Cookie': 'SUNWAY-ESCM-COOKIE=65cadb4f-fb66-4e88-9013-a48b5f9b974f; __jsluid_s=3c9c5b9244036fd4e2cc0923046ae21b; JSESSIONID=0ECC2EC0A01899A6F5047E5E50B6E854',
    'Origin': 'https://ec.minmetals.com.cn',
    'Pragma': 'no-cache',
    'Referer': 'https://ec.minmetals.com.cn/logonAction.do',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
}
# 获得公钥
res = sess.post('https://ec.minmetals.com.cn/open/homepage/public',headers=headers)
encrypt_key = res.text
with open('demo.js', 'r', encoding='utf-8') as f:
    js_code = f.read()
    ctx = execjs.compile(js_code)

data = {
    "inviteMethod": "",
    "businessClassfication": "",
    "mc": "",
    "lx": "ZBGG",
    "dwmc": "",
    "pageIndex": 5
}
param = ctx.call("getparam",encrypt_key,data)


json_data = {
    'param': param,
}

response = sess.post(
    'https://ec.minmetals.com.cn/open/homepage/zbs/by-lx-page',
    
    headers=headers,
    json=json_data,
)
print (response.status_code)
print (response.text)