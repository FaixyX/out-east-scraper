import requests
import json

cookies = {
    'ahoy_visitor': '1207f926-5dfd-4129-a7ec-716412b03710',
    'pxcts': 'ad3cd171-802e-11f0-8c28-e86809c41f9f',
    '_pxvid': 'ad3cc571-802e-11f0-8c28-b46526fe213f',
    '_gcl_au': '1.1.1120539877.1755959841',
    '_ga': 'GA1.2.75805814.1755959841',
    '_gid': 'GA1.2.220335530.1755959841',
    '_fbp': 'fb.1.1755959842225.878308468565253592',
    'ahoy_visit': 'f8d8261b-36c1-4a33-bacb-212ff7f791f1',
    '_gat_UA-109338842-1': '1',
    '_ga_NW9XTSBK65': 'GS2.2.s1755987178$o3$g0$t1755987178$j60$l0$h0',
    '_px3': '047c85ce5ece9404faf6fda3a1e42d472590380e9fc7a90f245779fca7c7aa05:/9HHjeP+z04JD6Do2iUZR9iSdY+3CHzn7BawP4kL42jlB0qsn+B08NVhJkRxYEwmt8LSuOLObelMkbgyUYbWnA==:1000:1LTekNBfBkPv0Lctp+q+TDMbkPbPtWeICai8WtiQ6SW9sgQr8JPrF9rgfTBQRbxRTd2R2psU224X8NEFd7emoZ5iJI5tzCajDE4yQOIdkPwxJyincc2AZo9R3F588lA/WydeRZRDEzAXCkkG/8kWSaWIEZhl81WxLZzmDwvCk7y6+cx9PRrpWL6w9fK/uarhQcQRIetGH41qcxpcm5zI5Nvoev+MBgDhNBw0YTNqIwY=',
    '_out_east_session': 'o9WGg1XVmdNRoYY5ymq7%2BfDgUXMZfqe1OrePDij%2FXG2MjsfJmia7%2BBMKsdQZRnkPihKxmkcupIdTxsJnh5LQ6lpNkDO7U26aHEj%2FbPy%2BCU1fUPXkG%2BzcTmVInm6%2Fqmo%2FG2jEByQbOmi9nALtQ4urNr8hyvcXy3QWcO2tzdpEUAJUqrpiv70POYFJykbCCppTAn5EE7aV1ZcJcUQzDkOFcJDM9RoMYO0ZBGohBbhPo0kGYb3ZlM0INFXYQsjMH6N%2FpDpTqkAv4YttXhjTCG9E1OJu8M%2B5d2Vnbg%3D%3D--wWkHJR9FExNBKhg8--yn8WQp9ejngPUQAnmlV4yQ%3D%3D',
}

headers = {
    'accept': 'application/json',
    'accept-language': 'en-US,en;q=0.9',
    'content-type': 'application/json; charset=UTF-8',
    'origin': 'https://outeast.com',
    'priority': 'u=1, i',
    'referer': 'https://outeast.com/for-sale/amagansett',
    'sec-ch-ua': '"Not;A=Brand";v="99", "Microsoft Edge";v="139", "Chromium";v="139"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 Edg/139.0.0.0',
    'x-csrf-token': 'EoqjEhfUucTKcYfJ9YitIA74tflx_KHcMmHFKWwMSl4Cvcu5cOYgczz-ocl5K5-_hRDhrC39FI-cjL2ZuOteHQ',
    # 'cookie': 'ahoy_visitor=1207f926-5dfd-4129-a7ec-716412b03710; pxcts=ad3cd171-802e-11f0-8c28-e86809c41f9f; _pxvid=ad3cc571-802e-11f0-8c28-b46526fe213f; _gcl_au=1.1.1120539877.1755959841; _ga=GA1.2.75805814.1755959841; _gid=GA1.2.220335530.1755959841; _fbp=fb.1.1755959842225.878308468565253592; ahoy_visit=f8d8261b-36c1-4a33-bacb-212ff7f791f1; _gat_UA-109338842-1=1; _ga_NW9XTSBK65=GS2.2.s1755987178$o3$g0$t1755987178$j60$l0$h0; _px3=047c85ce5ece9404faf6fda3a1e42d472590380e9fc7a90f245779fca7c7aa05:/9HHjeP+z04JD6Do2iUZR9iSdY+3CHzn7BawP4kL42jlB0qsn+B08NVhJkRxYEwmt8LSuOLObelMkbgyUYbWnA==:1000:1LTekNBfBkPv0Lctp+q+TDMbkPbPtWeICai8WtiQ6SW9sgQr8JPrF9rgfTBQRbxRTd2R2psU224X8NEFd7emoZ5iJI5tzCajDE4yQOIdkPwxJyincc2AZo9R3F588lA/WydeRZRDEzAXCkkG/8kWSaWIEZhl81WxLZzmDwvCk7y6+cx9PRrpWL6w9fK/uarhQcQRIetGH41qcxpcm5zI5Nvoev+MBgDhNBw0YTNqIwY=; _out_east_session=o9WGg1XVmdNRoYY5ymq7%2BfDgUXMZfqe1OrePDij%2FXG2MjsfJmia7%2BBMKsdQZRnkPihKxmkcupIdTxsJnh5LQ6lpNkDO7U26aHEj%2FbPy%2BCU1fUPXkG%2BzcTmVInm6%2Fqmo%2FG2jEByQbOmi9nALtQ4urNr8hyvcXy3QWcO2tzdpEUAJUqrpiv70POYFJykbCCppTAn5EE7aV1ZcJcUQzDkOFcJDM9RoMYO0ZBGohBbhPo0kGYb3ZlM0INFXYQsjMH6N%2FpDpTqkAv4YttXhjTCG9E1OJu8M%2B5d2Vnbg%3D%3D--wWkHJR9FExNBKhg8--yn8WQp9ejngPUQAnmlV4yQ%3D%3D',
}

json_data = {
    'search_sale': {
        'townNames': [
            'Amagansett',
        ],
        'status': [
            'for-sale',
        ],
        'order': 'Newest',
        'visibility': 'default',
        'fullTownNames': [
            'Amagansett',
            'Amagansett Dunes',
            'Amagansett North',
            'Amagansett South',
        ],
        'unitTypes': [],
        'smokingPolicy': 'Any',
        'petPolicy': 'Any',
        'Pool': False,
        'Tennis': False,
        'Central AC': False,
        'Fireplace': False,
        'Hot Tub': False,
        'Garage': False,
        'South of Highway': False,
        'Oceanfront': False,
        'Waterfront': False,
        'Waterview': False,
    },
    'page': 1,
}

response = requests.post('https://outeast.com/api/oe/search_sales', cookies=cookies, headers=headers, json=json_data)

# Extract the response data
data = response.json()

# Extract links from the items
links = []
if 'items' in data:
    for item in data['items']:
        if 'link' in item:
            links.append({
                'id': item.get('id'),
                'link': item['link'],
                'address': item.get('full_address')
            })

# Save links to a JSON file
with open('data/property_links.json', 'w') as f:
    json.dump(links, f, indent=4)

print(f"Saved {len(links)} property links to property_links.json")
print(f"Total properties found: {data.get('total_count', 0)}")