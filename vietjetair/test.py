import execjs
import requests
import json
import urllib.parse
import time
import random


with open("encrypt.js", "r", encoding="utf-8") as f:
    js_code = f.read()

ctx = execjs.compile(js_code)

public_key = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAok58IrYXjeFjb6hPgrcv
Kis43ARDVIqowS2AJKivDp4+8uKDCWnjzBZTsuVvwKPzvVCxBzON2/DPpHU3wnRt
dKSVzWju7HMKhuLxe04FsVw8+xvZTmguBj4jTczNLSLjK13lQr46J8j7JrmVUlPq
GxIL/Bd3HNAIFuarZQkDsgx5fvdNrMbmT4edr1b3A8wRkhfo9tuE5Tmlx0YVUwyb
zcI6hgLggCfNwwaClXyBt08NbGSIBcKYKjiQErND0EOnWcGyto7EhkpgGRfAeESo
3hbmsiabThLd4t9iOWVHFSl+7B0q+1IGFjSo9qkvNdMUI4ZYdIKq+nCHufpuFMl7
SwIDAQAB
-----END PUBLIC KEY-----"""

def encodeURIComponent_py(val):
    return urllib.parse.quote(val, safe="-_.!~*'()")

def object_to_query_params(obj: dict) -> str:
    parts = []
    for k, v in obj.items():
        key_enc = encodeURIComponent_py(str(k))
        if v is None or encodeURIComponent_py(str(v)) == 'null':
            data = ''
        else:
            data = encodeURIComponent_py(str(v))
        parts.append(f"{key_enc}={data}")
    return "&".join(parts)
def get_id():
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    r = ''.join(random.choice(chars) for _ in range(12))
    n = int(time.time() * 1000)
    return f"{r}-{n}"
data = {
    "adultCount": 1,
    "arrival": "SIN",
    "childCount": 0,
    "currency": "USD",
    "daysAfterDeparture": 0,
    "daysBeforeDeparture": 0,
    "departureDate": "2025-12-14", # 出发时间
    "departurePlace": "PKX",
    "infantCount": 0,
    "oneway": 1,
    "requestId":get_id(),
    "sessionId": None, # 这个值目前不写也可以获得数据，如果大批量测试，需要重新判断这个值
    "user-agent-ls-data": "", # 这个值目前不写也可以获得数据，如果大批量测试，需要重新判断这个值
    "x-power-web-s-d": "",# 这个值目前不写也可以获得数据，如果大批量测试，需要重新判断这个值
}
send_data = ctx.call("encryptRequest", data, public_key)
print("加密结果：", send_data)



headers = {
  'authority': 'vietjet-api.vietjetair.com',
  'accept': 'application/json',
  'accept-language': 'zh-cn',
  'cache-control': 'no-cache',
  'content-language': 'zh-cn',
  'content-type': 'application/json',
  'origin': 'https://www.vietjetair.com',
  'pragma': 'no-cache',
  'referer': 'https://www.vietjetair.com/',
  'sec-ch-ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
  'sec-ch-ua-mobile': '?0',
  'sec-ch-ua-platform': '"macOS"',
  'sec-fetch-dest': 'empty',
  'sec-fetch-mode': 'cors',
  'sec-fetch-site': 'same-site',
  'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

response = requests.request("PATCH", "https://vietjet-api.vietjetair.com/booking/api/v1/search-flight", headers=headers, data=send_data)

print(response.text)
