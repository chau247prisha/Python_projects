import qrcode

url = "https://www.wsj.com/finance/banking/jpmorgan-opened-a-bar-for-employees-if-only-they-could-get-in-d60e215f?mod=finance_feat2_banking_pos3"

filename = input("Enter the name you want of the file: ")
if not(filename.endswith(".png")):
    filename=filename+".png"

img=qrcode.make(url)
img.save(filename)