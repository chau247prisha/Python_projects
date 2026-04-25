from PyPDF2 import PdfWriter

merger = PdfWriter() #object of the class; will store the appended content
pdfs = []
n = int(input("How many pdfs do you want to merge?\n"))

for i in range(0,n): #this loop is to fill the pdfs list. final list will look like pdfs=["pdf1.pdf", "pdf2.pdf"...]
    name=input(f"Enter the name of pdf {i+1}: ")
    pdfs.append(name)

for pdf in pdfs:#this loop is to actually merge the pdfs. the list is iterated and each pdf is added to the merger object. this way you get the final merged pdf
    merger.append(pdf)

merger.write("merged-pdf.pdf")#this writes all the merged content into a file with name "merged-pdf" and extension .pdf
merger.close() #closes the object to ensure all resources are properly released and file is finalized. good practice to always write this