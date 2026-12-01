#读文件
#1.打开文件
# f = open("resources/文件操作入门.rtf","r",encoding = "utf-8")

#encoding = "utf-8" 是指定文件的编码格式为utf-8


#2.读取文件内容
# content = f.read()#读取文件所有内容
# print(content)

# content_list = f.readlines()
# for line in content_list:
#     print(line.strip())
#
# f = open("resources/文件操作入门2.rtf","w",encoding = "utf-8")
# #直接写入会把之前的内容覆盖
#
# #写入文件
# f.write("温哥真帅\n")
#
#
# #3关闭文件
#
# f.close()

#----------------------------------------------------------------

# f = open("resources/文件操作入门2.rtf","w",encoding = "utf-8")
# #直接写入会把之前的内容覆盖
# try:
#     #写入文件
#     f.write("dwqubdiq\n")
#     i = 1/3
#     dwqhduqw
# finally:
#     print("写入文件完成")
#     #3关闭文件
#
#     f.close()

#----------------------------------------------------------
#with是python3.0引入的语法，用于管理资源，确保文件在使用完毕后自动关闭
with open("resources/文件操作入门2.rtf","w",encoding = "utf-8") as f:
    f.write("你是猪吗")