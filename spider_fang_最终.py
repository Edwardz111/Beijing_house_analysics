import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import re

def scrape_fang_beijing_houses(base_url="https://www.fang.com/houses/esf_130157_bj", total_pages=17):
    """
    房天下北京二手房爬虫 - 增强字段提取版
    """
    
    columns = ['标题', '小区名', '地址', '总价(万)', '单价(元/㎡)', 
               '户型', '面积(㎡)', '朝向', '楼层', '中介姓名', '标签', '详情链接']
    
    all_data = []
    session = requests.Session()
    
    # 请求头
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Referer': 'https://www.fang.com/'
    }
    
    #先访问首页建立会话
    session.get("https://www.fang.com/", headers=headers, timeout=30)
    time.sleep(3)
    
    for page in range(1, total_pages + 1):
        retry_count = 0
        max_retries = 3
        
        while retry_count < max_retries:
            try:
                #URL索引 = 页码 + 30
                url_index = page + 30
                page_url = f"{base_url}-i{url_index}/"
                
                print(f"\n第 {page}/{total_pages} 页: {page_url}")
                print(f"尝试: {retry_count + 1}/{max_retries}")
                
                #更新Referer
                if page > 1:
                    headers['Referer'] = f"{base_url}-i{page + 29}/"
                
                #发送请求
                response = session.get(page_url, headers=headers, timeout=30)
                response.raise_for_status()
                response.encoding = 'utf-8'
                
                #检查验证码
                if '验证' in response.text and '验证码' in response.text:
                    print("触发验证码")
                    wait = random.uniform(15, 25)
                    time.sleep(wait)
                    retry_count += 1
                    continue
                
                #解析HTML
                soup = BeautifulSoup(response.text, 'html.parser')
                
                #查找所有房源条目
                #房源结构：h4标题 + p详细信息 + p地址 + p标签
                house_blocks = []
                h4_tags = soup.find_all('h4')
                
                for h4 in h4_tags:
                    # 检查是否是房源标题
                    a_tag = h4.find('a', href=re.compile(r'/chushou/\d+_'))
                    if a_tag:
                        house_blocks.append(h4)
                
                if not house_blocks:
                    print("未找到房源数据")
                    if retry_count < max_retries - 1:
                        time.sleep(random.uniform(8, 15))
                        retry_count += 1
                        continue
                    break
                
                print(f"发现 {len(house_blocks)} 个房源")
                
                #提取每个房源的信息
                for idx, h4 in enumerate(house_blocks):
                    try:
                        #标题和链接
                        a_tag = h4.find('a', href=re.compile(r'/chushou/\d+_'))
                        if not a_tag:
                            continue
                        
                        title = a_tag.get('title', '').strip()
                        link = a_tag['href']
                        if link.startswith('/'):
                            link = f"https://www.fang.com{link}"
                        
                        #获取详细信息（h4后面的p标签中）
                        #第一个p: 户型、面积、楼层、朝向、中介
                        detail_p = h4.find_next_sibling('p')
                        if not detail_p:
                            continue
                        
                        detail_text = detail_p.get_text(strip=True)
                        
                        #小区名和地址（第二个p）
                        add_p = detail_p.find_next_sibling('p')
                        community = ''
                        address = ''
                        if add_p:
                            add_text = add_p.get_text(strip=True)
                            parts = add_text.split(' ', 1)
                            community = parts[0] if parts else ''
                            address = parts[1] if len(parts) > 1 else ''
                        
                        #价格
                        price_span = h4.find_next('span', style=re.compile(r'color:#c00000|color:#ff0000', re.I))
                        if not price_span:
                            #备选：查找包含"万"和"元/㎡"的文本
                            price_text = h4.find_next(string=re.compile(r'\d+万.*\d+元/㎡'))
                            if price_text:
                                #提取总价和单价
                                price_match = re.search(r'(\d+\.?\d*)万.*(\d+\.?\d*)元/㎡', price_text)
                                if price_match:
                                    total_price = price_match.group(1)
                                    unit_price = price_match.group(2)
                                else:
                                    total_price = '0'
                                    unit_price = '0'
                            else:
                                total_price = '0'
                                unit_price = '0'
                        else:
                            total_price = price_span.get_text(strip=True).replace('万', '')
                            
                            #单价通常在总价后面
                            unit_price_text = price_span.find_next(string=True)
                            if unit_price_text and '元/㎡' in unit_price_text:
                                unit_price_match = re.search(r'(\d+)', str(unit_price_text))
                                unit_price = unit_price_match.group(1) if unit_price_match else '0'
                            else:
                                unit_price = '0'
                        
                        #标签（在第三个p标签）
                        tag_p = add_p.find_next_sibling('p') if add_p else None
                        tags = ''
                        if tag_p and 'label' in ' '.join(tag_p.get('class', [])):
                            tags = tag_p.get_text(' ', strip=True)
                        
                        #解析详细信息
                        parts = detail_text.split('_|_') if detail_text else []
                        
                        house_type = parts[0].strip() if len(parts) > 0 else ''
                        area = parts[1].strip() if len(parts) > 1 else ''
                        floor = parts[2].strip() if len(parts) > 2 else ''
                        orientation = parts[3].strip() if len(parts) > 3 else ''
                        agent = parts[4].strip() if len(parts) > 4 else ''
                        
                        #组装数据
                        house_data = {
                            '标题': title,
                            '小区名': community,
                            '地址': address,
                            '总价(万)': total_price,
                            '单价(元/㎡)': unit_price,
                            '户型': house_type,
                            '面积(㎡)': area,
                            '朝向': orientation,
                            '楼层': floor,
                            '中介姓名': agent,
                            '标签': tags,
                            '详情链接': link
                        }
                        
                        all_data.append(house_data)
                        
                    except Exception as e:
                        print(f"  解析第 {idx+1} 个房源时出错: {str(e)}")
                        continue
                
                print(f" 第 {page} 页成功提取 {len(all_data)} 条数据")
                break
                
            except Exception as e:
                print(f" 请求失败: {str(e)}")
                retry_count += 1
                if retry_count < max_retries:
                    time.sleep(random.uniform(8, 15))
                else:
                    print(f"第 {page} 页失败，跳过")
                    break
        
        #页间延迟
        if page < total_pages:
            delay = random.uniform(10, 18)
            print(f"等待 {delay:.1f} 秒...")
            time.sleep(delay)
    
    #保存数据
    if all_data:
        df = pd.DataFrame(all_data)
        
        #数据清洗
        df['单价(元/㎡)'] = pd.to_numeric(df['单价(元/㎡)'], errors='coerce')
        df['总价(万)'] = df['总价(万)'].astype(str).str.extract('(\d+\.?\d*)').astype(float)
        df['面积(㎡)'] = df['面积(㎡)'].astype(str).str.extract('([\d\.]+)').astype(float)
        
        output_file = 'tongzhou_houses_complete.csv'
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        
        print(f"\n{'='*60}")
        print(f"爬取完成！")
        print(f"共获取 {len(df)} 条数据")
        print(f"已保存至: {output_file}")
        
        print(f"\n数据预览:")
        print(df.head(10))
        
        # 统计信息
        print(f"\n统计信息:")
        unit_mean = df['单价(元/㎡)'].mean()
        total_median = df['总价(万)'].median()
        area_median = df['面积(㎡)'].median() 
        
        return df
    else:
        print("\n未获取到任何数据")
        return None

def main():
    BASE_URL = "https://www.fang.com/houses/esf_130170_bj"
    
    df = scrape_fang_beijing_houses(BASE_URL, total_pages=17)
    
    if df is not None:
        # 检查字段完整性
        missing_fields = []
        for col in ['总价(万)', '单价(元/㎡)', '面积(㎡)', '朝向', '楼层', '中介姓名']:
            if df[col].isna().all() or (df[col] == 0).all() or (df[col] == '').all():
                missing_fields.append(col)
        if len(df) >= 1000:
            print(f"\n成功！共 {len(df)} 条数据，")
        else:
            print(f"\n数据量: {len(df)} 条")

if __name__ == '__main__':
    main()