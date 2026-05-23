#配置文件
#-*-coding:utf-8-*-
#全局配置文件

import os
from dotenv import load_dotenv

#加载环境变量
load_dotenv()
#基础接口地址 （替换项目地址）
BASE_URL= os.getenv("BASE_URL")
"http://baidu.com"
#登陆测试账号
LOGIN_USER=os.getenv("LOGIN_USER","15800598839")
LOGIN_PWD = os.getenv("LOGIN_PWD","Wang@123456")
#请求头默认配置
HEADERS ={
   "Content-Type":"application/json;charset=UTF-8",
   "User-Agent":"Mozilla/5.0",
   "env":"prod",
   "idc":"hl"
}
#全局token（由conftest.py动态赋值）
TOKEN = " "
