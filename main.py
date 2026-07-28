import time

import requests
from lxml import etree

cookies = {
    '__jsluid_s': '9d96ae90de407f5d9cac44fe675011d1',
    'Hm_lvt_3b387970cdb803bd81d7f67e34d57668': '1785255194',
    'HMACCOUNT': '7CE86F9219FCB72D',
    '_ebc81c6d435065d480cb865bdbc4fec2': '43fe33a802fad24e9a2c845f4f922f9d61c76fe558462a40c2e815f88a16176f20c4774c38a1f1e70fd6188df466d7ad',
    '_ee965b7158f5ac6ba1d18e3e6bdf7644': '7219ffe1efc9decdde0f598dfc322a1c',
    '__guid': '203173143.1851297108210859500.1785255280947.8071',
    'count': '2',
    'Hm_lpvt_3b387970cdb803bd81d7f67e34d57668': '1785255299',
    'font_size': '',
    'screen_width': '',
}

headers = {
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Connection': 'keep-alive',
    'Referer': 'https://www.tadu.com/book/999879/100772265/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0',
    'X-Requested-With': 'XMLHttpRequest',
    'sec-ch-ua': '"Not;A=Brand";v="8", "Chromium";v="150", "Microsoft Edge";v="150"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': '__jsluid_s=9d96ae90de407f5d9cac44fe675011d1; Hm_lvt_3b387970cdb803bd81d7f67e34d57668=1785255194; HMACCOUNT=7CE86F9219FCB72D; _ebc81c6d435065d480cb865bdbc4fec2=43fe33a802fad24e9a2c845f4f922f9d61c76fe558462a40c2e815f88a16176f20c4774c38a1f1e70fd6188df466d7ad; _ee965b7158f5ac6ba1d18e3e6bdf7644=7219ffe1efc9decdde0f598dfc322a1c; __guid=203173143.1851297108210859500.1785255280947.8071; count=2; Hm_lpvt_3b387970cdb803bd81d7f67e34d57668=1785255299; font_size=; screen_width=',
}
def all_chapter():
    response = requests.get('https://www.tadu.com/book/catalogue/999879', cookies=cookies, headers=headers)
    tree = etree.HTML(response.text)
    a_list = tree.xpath('//*[@id="content"]/div[3]/div[2]/a')

    chapter_list = []
    for i,a in enumerate(a_list):
        domain = "https://www.tadu.com/getPartContentByCodeTable/"
        #拼接
        title = a.xpath('./text()')[0].strip()
        # https://www.tadu.com/book/catalogue/999879  索引2指的拼接后的href中book后的数字
        href =domain + a.xpath('./@href')[0].strip().split("/")[2] + "/" +str(i+1)#从0开始所以i+1
        chapter_list.append({"title":title,"href":href})
    #打印所有章节
    # print(chapter_list)
    return chapter_list


def download_chapter(chapter):
    #                            https://www.tadu.com/book            /catalogue/999879
    response = requests.get(chapter["href"], cookies=cookies, headers=headers)
    text = response.json()["data"]["content"]
    file_name = f'{chapter["title"]}.txt'


    with open(f"./books/{file_name}", 'w',encoding="utf-8") as f:
        f.write(text)
        print(f"{file_name} 下载成功")

if __name__ == '__main__':
    chapter_list = all_chapter() #调用得到所有章节
    for chapter in chapter_list:
        download_chapter(chapter)
        time.sleep(1)
    # download_chapter()


