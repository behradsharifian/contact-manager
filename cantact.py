from tkinter import Tk , Button, Entry, Label,Toplevel,Text
from tkinter.ttk import Treeview 

cantct_list=[{"id":1,"firstname":"behrad","lastname":"sharifian","phone":"09129237721"},
{"id":2,"firstname":"barad","lastname":"sharifian","phone":"09906436291"},
{"id":3,"firstname":"parmis","lastname":"hojat","phone":"09128179532"}]

window=Tk()
window.title("Contact Manager")
window.geometry("850x450")




window.grid_columnconfigure(0,weight=1)
window.grid_columnconfigure(1,weight=1)
window.grid_columnconfigure(2,weight=1)
window.grid_columnconfigure(3,weight=1)
window.grid_columnconfigure(4,weight=1)

window.grid_rowconfigure(2,weight=1)

def delete():
    celect_item=cantact_treeview.selection()
    for item in celect_item:
     cantact_data=cantact_treeview.item(item,"values")
     cantact_id=cantact_data[0]
     cantct_list[:]=[
        c for c in cantct_list
        if str(c["id"])!=str(cantact_id)]

     cantact_treeview.delete(item)
     for index,cantact in enumerate(cantct_list,start=1):
         cantact["id"]= index
    search()



def update ():
    celect_item=cantact_treeview.selection()
    if celect_item:
        item=celect_item[0]
        cantact_dita=cantact_treeview.item(item,"values")
        print(cantact_dita)
        edit_windoe=Toplevel(window)
        edit_windoe.title("update cantact")
        edit_windoe.geometry("350x250")



        Label(edit_windoe,text="firstname").grid(row=0,column=1)
        firstname_entry=Entry(edit_windoe)
        firstname_entry.grid(row=0,column=2)

        Label(edit_windoe,text="lastname").grid(row=1,column=1)
        lastname_entry=Entry(edit_windoe)
        lastname_entry.grid(row=1,column=2)


        Label(edit_windoe,text="phone").grid(row=2,column=1)
        phone_entry=Entry(edit_windoe)
        phone_entry.grid(row=2,column=2)


        firstname_entry.insert(0,cantact_dita[1])
        lastname_entry.insert(0,cantact_dita[2])
        phone_entry.insert(0,cantact_dita[3])
        
        def cleke_save():
           new_phone= phone_entry.get()
           new_firstname=firstname_entry.get()
           new_lastname=lastname_entry.get()
           cantact_treeview.item(item,values=(cantact_dita[0],new_firstname,new_lastname,new_phone))
           for contact in cantct_list:
                if contact["id"]==int (cantact_dita[0]):
                  contact["firstname"] = new_firstname
                  contact["lastname"] = new_lastname
                  contact["phone"] = new_phone
                  break
           cantact_treeview.item(item,values=(cantact_dita[0],new_firstname,new_lastname,new_phone))
           edit_windoe.destroy()
 
    save_button=Button(edit_windoe,text="save",command=cleke_save)
    save_button.grid(row=3,column=1,sticky="we",columnspan=2)
    

        
def search():
    data_search=search_entry.get().lower()
    for item in cantact_treeview.get_children():
        cantact_treeview.delete(item)
    for cantact in cantct_list:
        if   data_search in cantact["firstname"].lower() or \
             data_search in cantact["lastname"].lower() or \
             data_search in cantact["phone"] :
            cantact_treeview.insert("","end",values=(cantact["id"],cantact["firstname"],
           cantact["lastname"],cantact["phone"]))


def new_cantact ():
    new_window=Toplevel(window)
    new_window.title("new contact")
    new_window.geometry("350x250")

    name_label=Label(new_window,text="first name:")
    last_label=Label(new_window,text="last name:")
    phone_label=Label(new_window,text="phone namber:")

    name_label.grid(row=0,column=0)
    last_label.grid(row=1,column=0)
    phone_label.grid(row=2,column=0)

    name_entry=Entry(new_window,)
    last_entry=Entry(new_window,)
    phone_entry=Entry(new_window,)

    name_entry.grid(row=0,column=1)
    last_entry.grid(row=1,column=1)
    phone_entry.grid(row=2,column=1)

    
    def new_cantact_save():
     new_name= name_entry.get()
     new_last= last_entry.get()
     new_phone= phone_entry.get()

     new_id=len(cantct_list)+1
     new_cantact={"id":new_id,"firstname":new_name, "lastname":new_last, "phone":new_phone}
     cantct_list.append(new_cantact)
     cantact_treeview.insert("","end",values=(new_id,new_name,new_last,new_phone))
     new_window.destroy()

    save_button=Button(new_window,text="save",command=new_cantact_save)
    save_button.grid(row=3,column=0,columnspan=2,sticky="we", padx=10,pady=10)



def send_sms():
    sms_window=Toplevel(window)
    sms_window.title("messages")
    sms_window.geometry("350x250")

    celect_contact=cantact_treeview.selection()
    selected_numbers=[]

    for item in celect_contact:
        cantact_data=cantact_treeview.item(item,"values")
        selected_numbers.append(cantact_data[3])

    nambers_label=Label(sms_window,text=",".join(selected_numbers))
    nambers_label.pack()
    maseege_entry=Text(sms_window,width=35,height=5)
    maseege_entry.pack()

    def send_maseege():

     maseege=maseege_entry.get("1.0", "end-1c")
     print(maseege)
     sms_window.destroy()


    send_maseege_button=Button(sms_window,text="send",command=send_maseege)
    send_maseege_button.pack(fill="x",padx=33,pady=10,ipady=8)


search_entry=Entry(window)
search_entry.grid(row=0,column=0,sticky="ew",columnspan=4,padx=10,pady=10)

search_button=Button(window,text="search",command=search)
search_button.grid(row=0,column=4,sticky="we",padx=(0,10),pady=(0,10))

new_button=Button(window,text="new contact",command=new_cantact)
new_button.grid(row=1,column=0,padx=(0,10),pady=(0,10),sticky="ew")


update_button=Button(window,text="update",state="disabled",command=update)
update_button.grid(row=1,column=1,padx=(0,10),pady=(0,10),sticky="ew")

sms_button=Button(window,text="send sms",state="disabled",command=send_sms)
sms_button.grid(row=1,column=2,padx=(0,10),pady=(0,10),sticky="ew")

delete_button=Button(window,text="delete",state="disabled",command=delete)
delete_button.grid(row=1,column=3,padx=(0,10),pady=(0,10),sticky="ew")



cantact_treeview=Treeview(window,columns=("id","firstname","lastname","phone"),show="headings",selectmode="extended")
cantact_treeview.heading("id",text="ID")
cantact_treeview.heading("firstname",text="firstname")
cantact_treeview.heading("lastname",text="lastname")
cantact_treeview.heading("phone",text="phone")
cantact_treeview.grid(row=2,column=0,columnspan=5,padx=10,pady=10,sticky="ewns")

for cantact in cantct_list:
    cantact_treeview.insert("","end",values=(cantact["id"],
     cantact["firstname"],cantact["lastname"],cantact["phone"]))

def select_contact(event):
    select_item=cantact_treeview.selection()
    if select_item:
        delete_button.config(state="normal")
        update_button.config(state="normal")
        sms_button.config(state="normal")
        new_button.config(state="disabled")

cantact_treeview.bind("<<TreeviewSelect>>", select_contact)





window.mainloop()
