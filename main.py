import os
import requests as rq
from bs4 import BeautifulSoup as bs
from fake_useragent import UserAgent
from urllib.parse import urlparse, urljoin

def chk(web):
    return web.status_code == 200

def create_files(domain,path):
    father = "Web Scraper"
    base_dir = "Scraped_Websites"

    os.path.join(father, base_dir)
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)

    domain_dir = os.path.join(base_dir, domain)
    if not os.path.exists(domain_dir):
        os.makedirs(domain_dir)
    
    path_dir = os.path.join(base_dir, domain, path)
    if not os.path.exists(path_dir):
        os.makedirs(path_dir)

    horoscope_dir = os.path.join(path_dir, "Horoscope")
    if not os.path.exists(horoscope_dir):
        os.makedirs(horoscope_dir)
    
    anchor_tags_dir = os.path.join(path_dir, "Anchor_Tags")
    if not os.path.exists(anchor_tags_dir):
        os.makedirs(anchor_tags_dir)

    paragraph_dir  = os.path.join(path_dir, "Paragraph_Tags")
    if not os.path.exists(paragraph_dir):
        os.makedirs(paragraph_dir)
  
    image_dir  = os.path.join(path_dir, "Images")
    if not os.path.exists(image_dir):
        os.makedirs(image_dir)

    image_tag = os.path.join(image_dir, "Img_Tags")
    if not os.path.exists(image_tag):
        os.makedirs(image_tag)
    
    dload_img = os.path.join(image_dir, "Downloaded_Images")
    if not os.path.exists(dload_img):
        os.makedirs(dload_img)
    
    video_dir  = os.path.join(path_dir, "Video_Tags")
    if not os.path.exists(video_dir):
        os.makedirs(video_dir)
    
    iframe_dir  = os.path.join(path_dir, "Iframe_Tags")
    if not os.path.exists(iframe_dir):
        os.makedirs(iframe_dir)

    specialized_dir = os.path.join(path_dir, "Specialized_Search")
    if not os.path.exists(specialized_dir):
        os.makedirs(specialized_dir)


def perform(web, order, url, path):
    soup = bs(web.content, "html.parser")
    domain = urlparse(url).netloc

    if order == 1:
        file_path = os.path.join("Scraped_Websites", domain, path, "Horoscope", f"{path}.txt")
        with open(file_path, "a", encoding="utf-8") as file:
            if file.write(soup.prettify()):
                print("Horoscope has been Successfully Extracted!!")

    elif order == 2:
        a = soup.find_all("a")

        internal = []
        external = []

        for i in a:
            link = i.get("href")
            link = urljoin(url, link)  

            if urlparse(link).netloc == domain:
                internal.append(link)
            else:
                external.append(link)

        file_path = os.path.join("Scraped_Websites", domain, path, "Anchor_Tags", f"{path}_links.txt")
        with open(file_path, "w", encoding="utf-8") as file:
            
            file.write(f"Internal Links({len(internal)} Links): \n\n")
            for link in internal:
                file.write(link + "\n")
            
            file.write(f"\nExternal Links({len(external)} Links):\n\n")
            for link in external:
                file.write(link + "\n")
        
        print("Anchor Tags Links has been Successfully Extracted!!")

    elif order == 3:
        para = soup.find_all("p")
        # print("Preview of first 5 paragraphs: ")
        # for j in range(0,5):
        #     print(para[j].text)            
        
        file_path = os.path.join("Scraped_Websites", domain, path, "Paragraph_Tags", f"{path}_paragraph.txt")
        with open(file_path, "w", encoding="utf-8") as file:

            file.write(f"Paragrahs text are written below({len(para)} Paragraphs in Total): \n\n")
            for i in para:
                file.write(i.text)
        
        print("Paragraph Tags Text has been Successfully Extracted!!")

    elif order == 4:
        image = soup.find_all("img")
        choice = int(input("\nDo you want to Download(1) or Just copy image tags(2).\nEnter your choice = "))

        if choice == 1:
            for index, img_tag in enumerate(image, start=1):
                img_src = img_tag.get("src")
                
                if img_src:
                    image_url = urljoin(url, img_src)
                
                    try:
                        image_data = rq.get(image_url).content

                        file_path = os.path.join("Scraped_Websites", domain, path, "Images", "Downloaded_Images", f"Image_{index}.jpg")
                        with open(file_path, "wb") as file:
                            file.write(image_data)

                    except:
                        pass
            
            print("Images Extracted Sucessfully")

        elif choice == 2:
            file_path = os.path.join("Scraped_Websites", domain, path, "Images", "Img_Tags", f"{path}_image.txt")
            with open(file_path, "w", encoding="utf-8") as file:

                file.write(f"Images Tags are written below({len(image)} Images in Total): \n\n")
                for i in image:
                    file.write(i.get("src") + "\n")
        
            print("Image Tags Links has been Successfully Extracted!!")
        
        else: 
            print("Wrong choice or exited the scenario")
        
    elif order == 5:
        v = soup.find_all("video")

        file_path = os.path.join("Scraped_Websites", domain, path, "Video_Tags", f"{path}_video.txt")
        with open(file_path, "w", encoding="utf-8") as file:

            file.write(f"Video Tags are written below({len(v)} Videos in Total): \n\n")
            for i in v:
                file.write(i.get("src"))
        
        print("Video Tags Links has been Successfully Extracted!!")
        
    elif order == 6:
        ifr = soup.find_all("iframe")
       
        file_path = os.path.join("Scraped_Websites", domain, path, "Iframe_Tags", f"{path}_iframe.txt")
        with open(file_path, "w", encoding="utf-8") as file:

            file.write(f"Iframe Videos Tags are written below({len(ifr)} Irame Videos in Total): \n\n")
            for i in ifr:
                file.write(i.get("src"))
        
        print("Iframe Video Tags Links has been Successfully Extracted!!")

    elif order == 7:
        special = input("\nEnter want you want to search: \n")
        c_o_i = int(input("\nSelect From The Following: \n1.Search by id\n2.Search by class\n3.Search all\nEnter your choice: "))
        
        if c_o_i == 1:
            
            search_id = input("Enter the ID you want to search by: ")
            file_path = os.path.join("Scraped_Websites", domain, path, "Specialized_Search", f"{path}_{search_id}.txt")
            s_o = soup.find(special, id=search_id)  

            with open(file_path, "w", encoding="utf-8") as file:
                file.write(f"{special} Tags with id='{search_id}':\n\n")

                if s_o:  
                    file.write(s_o.text.strip())
            
            print("\nData Fetched!!")

        elif c_o_i == 2:
            
            search_class = input("Enter the class you want to search by: ")
            file_path = os.path.join("Scraped_Websites", domain, path, "Specialized_Search", f"{path}_{search_class}.txt")
            s_o = soup.find_all(special, class_ =search_class)  

            with open(file_path, "w", encoding="utf-8") as file:
                file.write(f"{special} Tags with class='{search_class}':\n\n")

                if s_o:
                    for i in s_o:  
                        file.write(i.text.strip())
            
            print("\nData Fetched!!")

        elif c_o_i == 3:
            
            file_path = os.path.join("Scraped_Websites", domain, path, "Specialized_Search", f"{path}_{special}.txt")
            s_o = soup.find_all(special)  

            with open(file_path, "w", encoding="utf-8") as file:
                file.write(f"{special} Tags:\n\n")

                if s_o:
                    for i in s_o:  
                        file.write(i.text.strip())
            
            print("\nData Fetched!!")

'''User-Interaction Starts From Here'''
print("************************************************************************************************")
print("\nWelcome to the Web Scraper program. Please Provide a URL below to begin with,")

ua = UserAgent()
uas = ua.chrome
req_head = {
    'user-agent': uas
}

url = input("Enter the Url: ")
web = rq.get(url, headers=req_head)

if chk(web):
    print("\nWebsite can be Scraped as it is founded...")

    domain = urlparse(url).netloc
    path = urlparse(url).path
    path = path.replace("/", "_")

    while True:
        order = int(input("\nEnter the code for operation:\n\n1.Extract the Horoscope\n2.Extract the Anchor Tag\n3.Extract the Text in Paragraphs\n4.Extract the Images\n5.Extract the Video Links\n6.Extract ther Iframe Video\n7.Specialized Search\n##To exit press any number rather than the given order number\n\nEnter: "))
        try:
            if order in range(1,8):
                create_files(domain,path)
                perform(web, order, url, path)
            else:
                print("\n\nThank you!!")
                break
        except ValueError:
            print("Invalid Input!")

else:
    print("Error, Url can't be reached, becase Error code: "+web.status_code+" is displayed!!!")