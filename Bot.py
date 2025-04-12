import time
from datetime import datetime
import decimal
import math
import random

import traceback
import requests
import requests
from eth_account.messages import encode_defunct
from web3 import Web3

from eth_keys import keys
from eth_utils import decode_hex
from eth_abi import encode
from eth_abi.packed import encode_packed
from uniswap_universal_router_decoder import RouterCodec, FunctionRecipient

import json
def generate_random_words(max_length=180):
    # 定义元音和辅音
    vowels = 'aeiou'
    consonants = 'bcdfghjklmnpqrstvwxyz'

    # 用于存储生成的单词
    words = []
    current_length = 0

    # 生成单词直到接近但不超过最大长度
    while current_length < max_length - 10:  # 留一些余地防止超出
        # 随机决定这个单词的长度(3-8个字符)
        word_length = random.randint(3, 8)

        # 生成单个单词
        word = ''
        start_with_consonant = random.choice([True, False])

        for i in range(word_length):
            if (i + start_with_consonant) % 2 == 0:
                word += random.choice(consonants)
            else:
                word += random.choice(vowels)

        # 如果加上这个单词和空格后会超出最大长度，就停止
        if current_length + len(word) + 1 > max_length:
            break

        words.append(word)
        current_length += len(word) + 1  # +1 是为了计入空格

    # 返回生成的单词字符串和统计信息
    result = ' '.join(words)
    return result

def getAbi(path):
    file = open(path, "rb")
    abi = json.load(file)
    #abi = fileJson['result']
    return abi
def getProxy(proxy=None):
    if proxy is None:
        return None
    proxy_arr = proxy.split(":")
    ip = proxy_arr[0]
    port = proxy_arr[1]
    username = proxy_arr[2]
    password = proxy_arr[3]
    if not proxy:
        return None
    proxies = {'http': f"http://{username}:{password}@{ip}:{port}",
               'https': f"http://{username}:{password}@{ip}:{port}"
    }
    return proxies

STABLE_PROXY = "geo.iproyal.com:12321:mango123:19930712zm_streaming-1_skipispstatic-1"
def getPubKeyByPrivKey(privKey): # 通过私钥得到钱包地址
    try:
        priv_key_bytes = decode_hex(privKey)
        privKey = keys.PrivateKey(priv_key_bytes)
        address = privKey.public_key.to_checksum_address()
        return address
    except:
        traceback.print_exc()
        return ""


RPC_URL_LIST = [
    "https://node.botanixlabs.dev"
]



class Bot:
    def __init__(self, token, proxy=STABLE_PROXY):
        self.token = None
        self.proxy = proxy
        self.user_agent = None








