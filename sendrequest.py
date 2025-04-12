import requests


# 第一个请求 - 获取奖励信息
def fetch_rewards():
    url = "https://hub.beamable.network/modules/rewards"

    headers = {
        "accept": "text/x-component",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
        "content-type": "text/plain;charset=UTF-8",
        "next-action": "00b3bd592839c488caa7894193c598d859283058c4",
        "next-router-state-tree": "%5B%22%22%2C%7B%22children%22%3A%5B%5B%22host%22%2C%22hub.beamable.network%22%2C%22d%22%5D%2C%7B%22children%22%3A%5B%22modules%22%2C%7B%22children%22%3A%5B%22profile%22%2C%7B%22children%22%3A%5B%22__PAGE__%22%2C%7B%7D%2C%22%2Fmodules%2Fprofile%22%2C%22refresh%22%5D%7D%5D%7D%2Cnull%2Cnull%5D%7D%2Cnull%2Cnull%5D%7D%2Cnull%2Cnull%2Ctrue%5D",
        "priority": "u=1, i",
        "sec-ch-ua": "\"Google Chrome\";v=\"135\", \"Not-A.Brand\";v=\"8\", \"Chromium\";v=\"135\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin"
    }

    # 构建请求体数据，模拟原始请求
    payload = [
        107,
        {
            "id": 7518,
            "attributionId": 11873897,
            "maxPerUser": 1,
            "purchases": 338835,
            "repeatable": True,
            "requirements": [],
            "reward": {
                "id": 12251,
                "resourceId": 5463,
                "resourceName": "First Month"
            },
            "soldOut": False,
            "tags": [
                {"tagType": "MaxPurchasePerUser"}
            ]
        },
        "rewards",
        1
    ]

    # 发送POST请求
    response = requests.post(url, headers=headers, json=payload)

    return response.status_code, response.text


# 第二个请求 - 获取任务信息
def fetch_launchquests():
    url = "https://hub.beamable.network/modules/launchquests/6205"

    headers = {
        "accept": "text/x-component",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
        "content-type": "text/plain;charset=UTF-8",
        "next-action": "00b3bd592839c488caa7894193c598d859283058c4",
        "next-router-state-tree": "%5B%22%22%2C%7B%22children%22%3A%5B%5B%22host%22%2C%22hub.beamable.network%22%2C%22d%22%5D%2C%7B%22children%22%3A%5B%22modules%22%2C%7B%22children%22%3A%5B%22profile%22%2C%7B%22children%22%3A%5B%22__PAGE__%22%2C%7B%7D%2C%22%2Fmodules%2Fprofile%22%2C%22refresh%22%5D%7D%5D%7D%2Cnull%2Cnull%5D%7D%2Cnull%2Cnull%5D%7D%2Cnull%2Cnull%2Ctrue%5D",
        "priority": "u=1, i",
        "sec-ch-ua": "\"Google Chrome\";v=\"135\", \"Not-A.Brand\";v=\"8\", \"Chromium\";v=\"135\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin"
    }

    # 根据提供的精确结构构建请求体数据
    payload = [
        {

            "additional": {
                "questId": 6205,
                "link": "https://x.com/Beamable/status/1887939418553737312"
            },
            "affirmType": {
                "questId": 6205,
                "affirm": "NonAffirmative"
            },
            "claimBehaviour": "ClaimThroughDetailsPage",
            "description": "ex. 'This quest is for x and y'",
            "detailsBehaviour": "DetailsPage",
            "fontAwesomeIcon": "fa-brands fa-square-x-twitter",
            "needsDetailsPage": True,
            "progress": 1,
            "questCompleted": False,
            "questId": 6205,
            "questName": "Share (Retweet) our Announcement",
            "questType": "ClickLink",
            "questTypeName": "ClickLink",
            "requires": 0,
            "rewardClaimed": False,
            "rewards": [
                {
                    "resource": {
                        "resourceId": 4543,
                        "projectId": 80,
                        "name": "Points"
                    },
                    "amount": 1500
                }
            ],
            "showDescription": False
        },
        1849,
        "launchquests",
        "4a7ea037-ff65-406f-aaf3-c064ac45fb7d",
        True,
        False
    ]

    # 发送POST请求
    response = requests.post(url, headers=headers, json=payload)

    return response.status_code, response.text, response.headers

# 运行两个请求函数
if __name__ == "__main__":
    # 获取奖励信息
    rewards_status, rewards_response = fetch_rewards()
    print(f"奖励请求状态码: {rewards_status}")
    print(f"奖励请求响应: {rewards_response[:200]}...")  # 只打印前200字符

    print("\n" + "-" * 50 + "\n")

    # 获取任务信息
    quests_status, quests_response = fetch_launchquests()
    print(f"任务请求状态码: {quests_status}")
    print(f"任务请求响应: {quests_response[:200]}...")  # 只打印前200字符

