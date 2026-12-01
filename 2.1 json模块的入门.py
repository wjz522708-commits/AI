import json

#写入json数据文件

user = {
    "name": "fww",
    "age": 90,
    "gender": "zhong",
    "hobbies": ["sleeping", "swimming"]
}
with open("resources/user.json", "w", encoding="utf-8") as f:
    json.dump(user, f, ensure_ascii=False, indent=4)
    # json.dump是将python对象写入json文件
    # indent是缩进的意思
    # ensure_ascii=False是让中文不被转义 默认为Ture

#读取json数据文件
with open("resources/user.json", "r", encoding="utf-8") as f:
    user = json.load(f)
    # json.load是读取json文件中的数据
    print(user)
