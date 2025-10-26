import yaml

class TvChannel:
   channelName =''  #类体
   channelUrl =''
   channelId =''
class TvSource:
   name =''  #类体
   url =''



tvSource =[]
uid=''
with open("iptv.yaml", encoding='utf-8') as file:
    data = yaml.safe_load(file)
    print('load config....:',data)
    uid = data['iptv']['uid']
    print(data['iptv']['sources'][0]['name'])
    print(data['iptv']['sources'][0]['url'])
for source in data['iptv']['sources']:
    tvs = TvSource()
    tvs.name = source['name']       
    tvs.url = source['url']
    tvSource.append(tvs)
    print(f"Source Name: {source['name']}, URL: {source['url']}")

# -*- coding: UTF-8 -*-
 
# 打开一个文件
channels =[]
print('load iptv.txt')
fo = open("iptv.txt", "r")
str= fo.readlines()
print ("读取的字符串是 : ", str[0])
for line in str:
    name = line.split(',')[0]
    url = line.split(',')[1]
    channel=  TvChannel()
    channel.channelName= name
    channel.channelId= url.split('/')[5]
    channels.append(channel)
print('read iptv.txt done')
# 关闭打开的文件
fo.close()

# #EXTM3U
# EXTINF:-1 group-title="国际",Babes
# ttp://88.212.7.11/live/test_basbes_hd_hevc/playlist.m3u8

fo = open("iptv.m3u8", "w")
fo.write( "#EXTM3U\n")
for channel in channels:
    for source in tvSource:
     fo.write(f"#EXTINF:-1,group-title=\"Adult\",{channel.channelName}\n")
     fo.write(f"{source.url}/iptv/{uid}/{channel.channelId}/index.m3u\n")


fo.close()
print('write iptv.m3u8 done')