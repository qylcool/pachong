import requests

cookies = {
    '__jsluid_s': '9d96ae90de407f5d9cac44fe675011d1',
    'Hm_lvt_3b387970cdb803bd81d7f67e34d57668': '1785255194',
    'HMACCOUNT': '7CE86F9219FCB72D',
    '_ebc81c6d435065d480cb865bdbc4fec2': '43fe33a802fad24e9a2c845f4f922f9d61c76fe558462a40c2e815f88a16176f20c4774c38a1f1e70fd6188df466d7ad',
    '_ee965b7158f5ac6ba1d18e3e6bdf7644': '7219ffe1efc9decdde0f598dfc322a1c',
    '__guid': '203173143.1851297108210859500.1785255280947.8071',
    'count': '2',
    'font_size': '',
    'screen_width': '',
    'Hm_lpvt_3b387970cdb803bd81d7f67e34d57668': '1785255412',
}

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Cache-Control': 'max-age=0',
    'Connection': 'keep-alive',
    'Referer': 'https://www.tadu.com/book/catalogue/999879',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0',
    'sec-ch-ua': '"Not;A=Brand";v="8", "Chromium";v="150", "Microsoft Edge";v="150"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': '__jsluid_s=9d96ae90de407f5d9cac44fe675011d1; Hm_lvt_3b387970cdb803bd81d7f67e34d57668=1785255194; HMACCOUNT=7CE86F9219FCB72D; _ebc81c6d435065d480cb865bdbc4fec2=43fe33a802fad24e9a2c845f4f922f9d61c76fe558462a40c2e815f88a16176f20c4774c38a1f1e70fd6188df466d7ad; _ee965b7158f5ac6ba1d18e3e6bdf7644=7219ffe1efc9decdde0f598dfc322a1c; __guid=203173143.1851297108210859500.1785255280947.8071; count=2; font_size=; screen_width=; Hm_lpvt_3b387970cdb803bd81d7f67e34d57668=1785255412',
}

response = requests.get('https://www.tadu.com/book/rank', cookies=cookies, headers=headers)
