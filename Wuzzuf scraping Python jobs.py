from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time

job_title=[]
company_name =[]
location = []
job_skill = []
links = []
salary = []
resposibilities = []
posted = []
page_num = 0
driver = webdriver.Chrome()
while True:
    try:
        # تشغيل المتصفح
        driver.get(f"https://wuzzuf.net/search/jobs/?a=hpb%7Cspbg&q=Python%20Developer&start={page_num}")

        # استنى شوية لحد ما الصفحة تخلص تحميل
        time.sleep(5)

        # خُد الـ HTML بعد التحميل
        soup = BeautifulSoup(driver.page_source, "lxml")

        page_limit= int(soup.find("span", {"class": "css-gsu2vu"}).strong.text)
        if (page_num>=page_limit//15):
            print("page limit reached")
            break
        # python jobs 
        job_titles = soup.find_all("h2", {"class": "css-193uk2c"})
        company_names = soup.find_all("a", {"class": "css-ipsyv7"})
        locations = soup.find_all("span", {"class": "css-16x61xq"})
        job_skills = soup.find_all("div", {"class": "css-1rhj4yg"})
        posted_new = soup.find_all("div", {"class": "css-eg55jf"})
        posted_old = soup.find_all("div", {"class": "css-1jldrig"})

        posted_elements = [*posted_new, *posted_old]
        posted_texts = [p.get_text(strip=True) for p in posted_elements]

        for i in range(len(job_titles)):
            links.append(job_titles[i].find("a").attrs['href'])
            job_title.append(job_titles[i].text.strip())
            company_name.append(company_names[i].text.strip())
            location.append(locations[i].text.strip())
            job_skill.append(job_skills[i].text.strip())

            if i < len(posted_texts):
                posted.append(posted_texts[i])
            else:
                posted.append("Not found")

        page_num += 1
        print("page switched")

    except:
        print("An error occurred:")
        break

for link in links:
    driver.get(link)
    time.sleep(5)
    soup = BeautifulSoup(driver.page_source, "lxml")

    # ---------------- SALARY ----------------
    salary_text = "Not found"
    for label in soup.find_all(["span", "div"]):
        if label.get_text(strip=True) == "Salary:":
            next_el = label.find_next(["span", "div"])
            if next_el:
                salary_text = next_el.get_text(strip=True)
            break
    salary.append(salary_text)

    # ---------------- RESPONSIBILITIES ----------------
    response_text = "Not found"
    req_div = soup.find("div", {"class": "css-1lqavbg"})
    if req_div and req_div.ul:
        li_tags = req_div.ul.find_all("li")
        if li_tags:
            response_text = " | ".join([li.text.strip() for li in li_tags])
    resposibilities.append(response_text)

# print(posted_texts)
# print(resposibilities)
# print(salary)
# print(job_title)
# print(company_name)
# print(location)
# print(job_skill)
# print(links)


#create csv file and fill it with the data from web scraping
import csv

from itertools import zip_longest
file_list= [job_title,company_name,location,job_skill,links, salary, resposibilities, posted]
exported = zip_longest(*file_list)
with open('D:/Data science Course/Python/jobs.csv', 'w', newline='', encoding='utf-8-sig') as myfile:
    writer = csv.writer(myfile)
    writer.writerow(['Job Title', 'Company Name', 'Location', 'Job Skills', 'Links','Salary','Resposibilities', 'Posted'])
    writer.writerows(exported)


# إغلاق المتصفح
driver.quit()
