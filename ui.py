import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from client import*
from tkinter import messagebox
from PIL import Image
import os
def creat_window():
    win=ctk.CTk()
    ctk.set_appearance_mode("light")
    win.title("Iran Post Administration")
    win.geometry("1100x700")
    win.resizable(width=True,height=True)
    win.configure(fg_color="#F5F7F5")
    return win
def panned_window(win):
    pan=tk.PanedWindow(win)
    pan.pack(fill="both",expand=True)
    return pan
def left_frame(pan):
    frame=ctk.CTkFrame(pan,fg_color="#173D32",width=240,corner_radius=0)
    pan.add(frame)
    return frame
def right_frame(pan):
    frame=ctk.CTkFrame(pan,fg_color="#F5F7F5",corner_radius=0)
    pan.add(frame)
    return frame
def sidebar_title(sidebar):
    logo=ctk.CTkLabel(sidebar,text="📦",text_color="#FFFFFF",font=("Arial",35))
    logo.pack(pady=(30,5))
    title=ctk.CTkLabel(sidebar,text="PACKAGE MANAGER",text_color="#FFFFFF",font=("Arial",19,"bold"))
    title.pack(pady=5)
    subtitle=ctk.CTkLabel(sidebar,text="PACKAGE TRACKING SYSTEM",text_color="#AFC8BC",font=("Arial",9))
    subtitle.pack(pady=(0,20))
    line=ctk.CTkFrame(sidebar,height=2,fg_color="#28604D")
    line.pack(fill="x",padx=20)
    return title
def sidebar_buttons(sidebar):
    dashboard_btn=ctk.CTkButton(sidebar,text="🏠   Dashboard",width=205,height=45,anchor="w",font=("Arial",14),text_color="#FFFFFF",fg_color="#205344",hover_color="#26966B",corner_radius=10)
    dashboard_btn.pack(pady=7,padx=15)
    packages_btn=ctk.CTkButton(sidebar,text="📦   Packages",width=205,height=45,anchor="w",font=("Arial",14),text_color="#FFFFFF",fg_color="#205344",hover_color="#26966B",corner_radius=10)
    packages_btn.pack(pady=7,padx=15)
    register_btn=ctk.CTkButton(sidebar,text="➕   Register Package",width=205,height=45,anchor="w",font=("Arial",14),text_color="#FFFFFF",fg_color="#205344",hover_color="#26966B",corner_radius=10)
    register_btn.pack(pady=7,padx=15)
    search_btn=ctk.CTkButton(sidebar,text="🔎   Search Package",width=205,height=45,anchor="w",font=("Arial",14),text_color="#FFFFFF",fg_color="#205344",hover_color="#26966B",corner_radius=10)
    search_btn.pack(pady=7,padx=15)
    return dashboard_btn,packages_btn,register_btn,search_btn
def activated_button(active_btn,buttons):
    for i in buttons:
        i.configure(fg_color="#205344")
    active_btn.configure(fg_color="#26966B")
def main_header(main_frame):
    header=ctk.CTkFrame(main_frame,fg_color="#FFFFFF",height=80,corner_radius=12)
    header.pack(fill="x",padx=25,pady=20)
    return header
def header_title(header):
    title=ctk.CTkLabel(header,text="Dashboard",text_color="#173D32",font=("Arial",22,"bold"))
    title.pack
    return title
def check_search_text(event,clear_button):
    if event.widget.get().strip():
        clear_button.pack(side="left",padx=5)
    else:
        clear_button.pack_forget()
def clear_search(search,clr_button,result_frame):
    search.delete(0,"end")
    clr_button.pack_forget()
    result_frame.pack_forget()
def search_bar(header):
    search_frame=ctk.CTkFrame(header,fg_color="transparent")
    search_frame.pack(fill="x",padx=20,pady=15)
    result_frame=ctk.CTkFrame(header,fg_color="#FFFFFF",corner_radius=10,border_width=1,border_color="#DCE5DF")
    search=ctk.CTkEntry(search_frame,placeholder_text="Search Package...",width=350,height=40,corner_radius=10,border_color="#21DC37",fg_color="#FFFFFF",text_color="#202B26")
    search.pack(side="left",padx=5)
    search_btn=ctk.CTkButton(search_frame,text="Search",fg_color="#55C01C",hover_color="#2CA710",width=100,height=40)
    search_btn.pack(side="left",padx=5)
    clr_btn=ctk.CTkButton(search_frame,text="Clear",fg_color="#FB0000",hover_color="#A42525",width=80,height=40,command=lambda:clear_search(search,clr_btn,result_frame))
    search.bind("<KeyRelease>",lambda event:check_search_text(event,clr_btn),add="+")
    search.bind("<KeyRelease>",lambda event: update_search_results(event,result_frame),add="+")
    return search,search_btn,clr_btn,result_frame
def show_search_results(result_frame, results):
    for widget in result_frame.winfo_children():
        widget.destroy()
    if not results:
        label=ctk.CTkLabel(result_frame,text="No results found!",text_color="#A42525",font=("Arial",13))
        label.pack(pady=15)
    else:
        for i in results:
            result=ctk.CTkFrame(result_frame,fg_color="#F5F8F5",corner_radius=10,border_width=1,border_color="#DCE5DF")
            result.pack(fill="x",padx=10,pady=5)
            hover_effect(result)
            recipient=ctk.CTkLabel(result,text=i["first_name"]+" "+i["last_name"],text_color="#173D32",font=("Arial",14,"bold"))
            recipient.pack(anchor="w",padx=15,pady=(10,2))
            details=ctk.CTkLabel(result,text=f"{i["tracking_code"]}  |  {i["carrier"]}  |  {i["status"]}",text_color="#68766D",font=("Arial",12))
            details.pack(anchor="w",padx=15,pady=(2,10))
            result.bind("<Button-1>",lambda event,package=i:show_package_details(package))
            recipient.bind("<Button-1>",lambda event,package=i:show_package_details(package))
            details.bind("<Button-1>",lambda event,package=i:show_package_details(package))
def update_search_results(event,result_frame):
    question=event.widget.get().strip()
    if not question:
        result_frame.pack_forget()
        return
    results=search_packages(question)
    show_search_results(result_frame,results)
def status_frame(main_frame):
    frame=ctk.CTkFrame(main_frame,fg_color="transparent")
    frame.pack(fill="x",pady=15,padx=15)
    return frame
def status_card(master,title,number,color):
    card=ctk.CTkFrame(master,fg_color="#FFFFFF",width=220,height=145,corner_radius=15,border_width=1,border_color="#147119")
    card.pack(side="left",padx=12,pady=10,fill="both",expand=True)
    card.pack_propagate(False)
    color_line=ctk.CTkFrame(card,fg_color=color,height=5,corner_radius=2)
    color_line.pack(fill="x")
    title_lbl=ctk.CTkLabel(card,text=title,text_color="#7B8780",font=("Arial",14))
    title_lbl.pack(pady=(20,5))
    number_lbl=ctk.CTkLabel(card,text=str(number),text_color=color,font=("Arial",14,"bold"))
    number_lbl.pack(pady=5)
    return number_lbl
def update_status_cards(sent_lbl,transit_lbl,delivered_lbl):
    packages=get_packages()
    sent=0
    transit=0
    delivered=0
    for i in packages:
        if i["status"]=="Sent":
            sent=sent+1
        elif i["status"]=="In Transit":
            transit=transit+1
        elif i["status"]=="Delivered":
            delivered=delivered+1
    sent_lbl.configure(text=str(sent))
    transit_lbl.configure(text=str(transit))
    delivered_lbl.configure(text=str(delivered))
def packages_section(main_frame):
    section=ctk.CTkFrame(main_frame,fg_color="#FFFFFF",corner_radius=15,border_width=1,border_color="#E1E9E3")
    section.pack(fill="both",expand=True,padx=25,pady=15)
    return section
def packages_title(section):
    title=ctk.CTkLabel(section,text="Recent Packages",text_color="#173D32",font=("Arial",20,"bold"))
    title.pack(anchor="w",padx=20,pady=20)
    return title
def packages_table(section):
    style=ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview",background="#FFFFFF",foreground="#202B26",rowheight=42,fieldbackground="#FFFFFF",font=("Arial",11),borderwidth=0)
    style.configure("Treeview.Heading",background="#173D32",foreground="#FFFFFF",font=("Arial",11,"bold"),relief="flat",padding=12)
    style.map("Treeview",background=[("selected","#D7EDE2")],foreground=[("selected","#173D32")])
    columns=("tracking_code","recipient_name","carrier","status")
    table_container=ctk.CTkFrame(section,fg_color="transparent")
    table_container.pack(fill="both",expand=True,padx=15,pady=10)
    table=ttk.Treeview(table_container,columns=columns,show="headings",height=10)
    table.heading("tracking_code",text="Tracking Code")
    table.heading("recipient_name",text="Recipient Name")
    table.heading("carrier",text="Carrier")
    table.heading("status",text="Status")
    table.column("tracking_code",width=200,anchor="center")
    table.column("recipient_name",width=200,anchor="center")
    table.column("carrier",width=160,anchor="center")
    table.column("status",width=150,anchor="center")
    scrollbar=ttk.Scrollbar(table_container,orient="vertical",command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)
    table.grid(row=0,column=0,sticky="nsew")
    scrollbar.grid(row=0,column=1,sticky="ns")
    table_container.grid_rowconfigure(0,weight=1)
    table_container.grid_columnconfigure(0,weight=1)
    table.tag_configure("Sent",foreground="#2878B5")
    table.tag_configure("In Transit",foreground="#D18A21")
    table.tag_configure("Delivered",foreground="#26966B")
    return table
def register_section(master):
    section=ctk.CTkFrame(master,fg_color="#FFFFFF",corner_radius=15,border_width=1,border_color="#E1E9E3")
    section.pack(fill="both",expand=True,padx=25,pady=15)
    return section
def register_title(section):
    title=ctk.CTkLabel(section,text="Register New Package",text_color="#173D32",font=("Arial",22,"bold"))
    title.pack(anchor="w",padx=25,pady=25)
    return title
def recipient_entery(section):
    f_name_lbl=ctk.CTkLabel(section,text="First Name",text_color="#202B26",font=("Arial",14,"bold"))
    f_name_lbl.pack(anchor="w",padx=25,pady=(10,5))
    first_name=ctk.CTkEntry(section,placeholder_text="Enter First Name...",width=350,height=40,corner_radius=8)
    first_name.pack(anchor="w",padx=25,pady=5)
    first_name_err=ctk.CTkLabel(section,text="This Field is Required",text_color="#C62828",height=12,font=("Arial",11))
    first_name_err.pack(anchor="w",padx=25)
    l_name_lbl=ctk.CTkLabel(section,text="Last Name",text_color="#202B26",font=("Arial",14,"bold"))
    l_name_lbl.pack(anchor="w",padx=25,pady=(10,5))
    last_name=ctk.CTkEntry(section,placeholder_text="Enter Last Name",width=350,height=40,corner_radius=8)
    last_name.pack(anchor="w",padx=25,pady=5)
    last_name_err=ctk.CTkLabel(section,text="This Field is Required",text_color="#C62828",height=12,font=("Arial",11))
    last_name_err.pack(anchor="w",padx=25)
    return first_name,last_name,first_name_err,last_name_err
def track_entry(section):
    lbl=ctk.CTkLabel(section,text="Tracking Code",text_color="#202B26",font=("Arial",14,"bold"))
    lbl.pack(anchor="w",padx=25,pady=(15,5))
    input1=ctk.CTkEntry(section,placeholder_text="Enter The Tracking Code...",width=350,height=40,corner_radius=8)
    input1.pack(anchor="w",padx=25,pady=5)
    tracking_err=ctk.CTkLabel(section,text="This Field is Required!",text_color="#C62828",height=12,font=("Arial",11))
    tracking_err.pack(anchor="w",padx=25)
    return input1,tracking_err
def carrier_menu(section):
    lbl=ctk.CTkLabel(section,text="Carrier",text_color="#202B26",font=("Arial",14,"bold"))
    lbl.pack(anchor="w",padx=25,pady=(15,5))
    menu=ctk.CTkOptionMenu(section,values=["Imperial Iranian Post","Tipax","Chapar","Other"],width=350,height=40,fg_color="#26966B",button_color="#207A57",button_hover_color="#173D32",dropdown_fg_color="#FFFFFF",dropdown_hover_color="#D8EDE2",dropdown_text_color="#173D32",text_color="#FFFFFF")
    menu.pack(anchor="w",padx=25,pady=5)
    return menu
def menu_status(section):
    lbl=ctk.CTkLabel(section,text="Intial Status",text_color="#202B26",font=("Arial",14,"bold"))
    lbl.pack(anchor="w",padx=25,pady=(15,5))
    menu=ctk.CTkOptionMenu(section,values=["Sent","In Transit","Delivered"],width=350,height=40)
    menu.pack(anchor="w",padx=25,pady=5)
    return menu
def on_register(first_name,last_name,tracking,carrier,status,table,all_packages_table,refresh_dashboard,first_name_err,last_name_err,tracking_err,message):
    message.configure(text="")
    first_name_data=first_name.get().strip()
    last_name_data=last_name.get().strip()
    tracking_data=tracking.get().strip()
    carrier_data=carrier.get()
    status_data=status.get()
    is_valid=True
    if not first_name_data:
        first_name_err.configure(text="This Field is Required")
        is_valid=False
    else:
        first_name_err.configure(text="")
    if not last_name_data:
        last_name_err.configure(text="This Field is Required")
        is_valid=False
    else:
        last_name_err.configure(text="")
    if not tracking_data:
        tracking_err.configure(text="This Field is Required")
        is_valid=False
    else:
        tracking_err.configure(text="")
    if tracking_data and not tracking_data.isdigit():
        tracking_err.configure(text="Only Numbers Are Allowed!")
        is_valid=False
    elif tracking_data and len(tracking_data)!=10:
        tracking_err.configure(text="Tracking Code Must Be 10 Digits")
        is_valid=False
    if not is_valid:
        return
    result=register_package(first_name_data,last_name_data,tracking_data,carrier_data,status_data)
    if result==False:
        message.configure(text="Registration Faild! Tracking Code Already Exists!",text_color="#C62828")
        return
    packages=get_packages()
    new_package=packages[-1]
    package_id=str(new_package["id"])
    value=(tracking_data,first_name_data+" "+last_name_data,carrier_data,status_data)
    table.insert("","end",iid=package_id,values=value,tags=(status_data,))
    all_packages_table.insert("","end",iid=package_id,values=value,tags=(status_data,))
    refresh_dashboard()
    message.configure(text="Package Registered Successfully!",text_color="#26966B")
def register_button(section,first_name,last_name,tracking,carrier,status,table,all_packages_table,refresh_dashboard,first_name_err,last_name_err,tracking_err,message):
    btn=ctk.CTkButton(section,text="Register Package",width=350,height=45,corner_radius=10,fg_color="#26966B",hover_color="#207A57",text_color="#FFFFFF",font=("Arial",14,"bold"),command=lambda:on_register(first_name,last_name,tracking,carrier,status,table,all_packages_table,refresh_dashboard,first_name_err,last_name_err,tracking_err,message))
    btn.pack(anchor="w",padx=25,pady=8)
    return btn
def all_packages_title(section):
    title=ctk.CTkLabel(section,text="All Packages",text_color="#173D32",font=("Arial",20,"bold"))
    title.pack(anchor="w",padx=20,pady=20)
    return title
def delete_selected_package(table,all_packages_table,refresh_dashboard):
    option=table.selection()
    if option:
        confirm=messagebox.askyesno("Delete Confirmation","Are you Sure You Want To Delete This Package?")
        if not confirm:
            return
        package_id=option[0]
        values=table.item(package_id,"values")
        tracking_code=values[0]
        remove_package(tracking_code)
        table.delete(package_id)
        if all_packages_table.exists(package_id):
            all_packages_table.delete(package_id)
        refresh_dashboard()
        messagebox.showinfo("Successful Delete","Package Deleted Successfully!")
def delete_button(section,table,all_packages_table,refresh_dashboard):
    btn=ctk.CTkButton(section,text="Delete Selected Package",width=220,height=40,fg_color="#C94C4C",hover_color="#A93636",text_color="#FFFFFF",command=lambda:delete_selected_package(table,all_packages_table,refresh_dashboard))
    btn.pack(anchor="e",padx=20,pady=10,before=table.master)
    return btn
def load_table_data(table):
    packages=get_packages()
    for i in packages:
        values=(i["tracking_code"],i["first_name"]+" "+i["last_name"],i["carrier"],i["status"])
        table.insert("","end",iid=str(i["id"]),values=values,tags=(i["status"],))
def show_package_details(package):
    win=ctk.CTkToplevel()
    win.title("Package Details")
    win.geometry("650x600")
    win.resizable(False,False)
    win.configure(fg_color="#F5F7F5")
    head=ctk.CTkFrame(win,fg_color="#173D32",corner_radius=2,height=155)
    head.pack(fill="x")
    head.pack_propagate(False)
    title=ctk.CTkLabel(head,text="PACKAGE TRACKER",text_color="#B9D8C6",font=("Arial",11,"bold"))
    title.pack(anchor="w",padx=25,pady=(18,5))
    head2=ctk.CTkLabel(head,text="Package Details",text_color="#FFFFFF",font=("Arial",25,"bold"))
    head2.pack(anchor="w",padx=25,pady=3)
    tracking=ctk.CTkLabel(head,text=f"Tracking Code: {package["tracking_code"]}",text_color="#D1E5D8",font=("Arial",13))
    tracking.pack(anchor="w",padx=25,pady=5)
    info_frame=ctk.CTkFrame(win,fg_color="transparent")
    info_frame.pack(fill="both",expand=True,padx=25,pady=(20))
    info_title=ctk.CTkLabel(info_frame,text="Package Information",text_color="#173D32",font=("Arial",18,"bold"))
    info_title.pack(anchor="w",pady=(5,12))
    card_frame=ctk.CTkFrame(info_frame,fg_color="transparent")
    card_frame.pack(fill="both",expand=True,padx=5,pady=5)
    card_frame.grid_columnconfigure(0,weight=1,uniform="cards")
    card_frame.grid_columnconfigure(1,weight=1,uniform="cards")
    card_frame.grid_rowconfigure(0,weight=1,uniform="cards")
    card_frame.grid_rowconfigure(1,weight=1,uniform="cards")
    card_frame.grid_rowconfigure(2,weight=1,uniform="cards")
    status_colors={"Sent":"#2878B5","In Transit":"#D18A21","Delivered":"#26966B"}
    details=[("First Name",package["first_name"]),("Last Name",package["last_name"]),("Carrier",package["carrier"]),("Package ID",package["id"]),("Status", package["status"])]
    for index, (i,y) in enumerate(details):
        row=index//2
        column=index%2
        card=ctk.CTkFrame(card_frame,fg_color="#FFFFFF",corner_radius=15,border_width=1,border_color="#DCE5DF")
        card.grid(row=row,column=column,sticky="nsew",padx=8,pady=8)
        card.grid_propagate(False)
        value_color="#173D32"
        if i=="Status":
            value_color=status_colors.get(y,"#7B8780")
        lbl=ctk.CTkLabel(card,text=i,text_color="#7B8780",font=("Arial",12))
        lbl.pack(anchor="w",padx=15,pady=(15,5))
        value_lbl=ctk.CTkLabel(card,text=str(y),text_color=value_color,font=("Arial",15,"bold"))
        value_lbl.pack(anchor="w",padx=15,pady=5)
    win.grab_set()
def hover_effect(widget):
    widget.bind("<Enter>",lambda event:widget.configure(fg_color="#E2F0E7"))
    widget.bind("<Leave>",lambda event:widget.configure(fg_color="#F5F8F5"))
def creat_no_result(master):
    page=ctk.CTkFrame(master,fg_color="#F5F7F5")
    title=ctk.CTkLabel(page,text="No Results Found!",font=("Arial",28,"bold"))
    title.pack(pady=(100,15))
    message=ctk.CTkLabel(page,text="We couldn't Find any Package that Matches Your Search!",font=("Arial",14),text_color="#7B8780")
    message.pack(pady=5)
    question_lbl=ctk.CTkLabel(page,text="",font=("Arial",17,"bold"),text_color="#C94C4C")
    question_lbl.pack(pady=15)
    back_btn=ctk.CTkButton(page,text="Back to Dashboard",fg_color="#26966B",hover_color="#207A57",width=180,height=40)
    back_btn.pack(pady=20)
    return page,question_lbl,back_btn
def search_page_ui(master):
    search_frame=ctk.CTkFrame(master,fg_color="transparent")
    search_frame.pack(fill="both",expand=True,padx=25,pady=25)
    title=ctk.CTkLabel(search_frame,text="Search Packages",font=("Arial",26,"bold"),text_color="#263C30")
    title.pack(anchor="w",pady=(10,5))
    description=ctk.CTkLabel(search_frame,text="Search Packages by Recipient or Tracking Code",font=("Arial",14),text_color="#7B8780")
    description.pack(anchor="w",pady=(0,25))
    search_card=ctk.CTkFrame(search_frame,fg_color="#FFFFFF",corner_radius=15,border_width=3,border_color="#12D31B")
    search_card.pack(fill="x",pady=10)
    search_title=ctk.CTkLabel(search_card,text="Find a Package",font=("Arial",18,"bold"),text_color="#263C30")
    search_title.pack(anchor="w",padx=25,pady=(20,5))
    search_description=ctk.CTkLabel(search_card,text="Enter Recipient or Tracking Code Below",font=("Arial",12),text_color="#7B8780")
    search_description.pack(anchor="w",padx=25,pady=(0,15))
    row=ctk.CTkFrame(search_card,fg_color="transparent")
    row.pack(fill="x",padx=25,pady=(0,25))
    search_input=ctk.CTkEntry(row,placeholder_text="Recipient or Tracking Code...",height=45,corner_radius=10,border_width=3,border_color="#26966B",fg_color="#FFFFFF",text_color="#263C30")
    search_input.pack(side="left",fill="x",expand=True,padx=(0,10))
    search_btn=ctk.CTkButton(row,text="Search",width=120,height=45,corner_radius=10,fg_color="#26966B",hover_color="#207A57",text_color="#FFFFFF",font=("Arial",14,"bold"))
    search_btn.pack(side="left")
    result_title=ctk.CTkLabel(search_frame,text="Search Results",font=("Arial",19,"bold"))
    result_title.pack(anchor="w",pady=(25,10))
    results_frame=ctk.CTkFrame(search_frame,fg_color="#FFFFFF",corner_radius=15,border_width=1,border_color="#E1E9E3")
    results_frame.pack(fill="both",expand=True,pady=(0,10))
    empty_lbl=ctk.CTkLabel(results_frame,text="Search for a Package to See The Results Here.",font=("Arial",14),text_color="#929C95")
    empty_lbl.pack(expand=True)
    return search_frame,search_input,search_btn,results_frame
def show_search_page_results(results_frame,result):
    for i in results_frame.winfo_children():
        i.destroy()
    if not result:
        empty_lbl=ctk.CTkLabel(results_frame,text="No Packages Found!",font=("Arial",16,"bold"),text_color="#C94C4C")
        empty_lbl.pack(expand=True)
        return
    for y in result:
        result_card=ctk.CTkFrame(results_frame,fg_color="#F5F7F5",corner_radius=10)
        result_card.pack(fill="x",padx=15,pady=8)
        package_info=ctk.CTkLabel(result_card,text=f"{y["first_name"]} {y["last_name"]} |  {y["tracking_code"]}",font=("Arial",14,"bold"),text_color="#263C30")
        package_info.pack(side="left",padx=15,pady=15)
        status_lbl=ctk.CTkLabel(result_card,text=y["status"],font=("Arial",12),text_color="#26966B")
        status_lbl.pack(side="left",padx=10)
        details_btn=ctk.CTkButton(result_card,text="Details",width=90,height=32,fg_color="#26966B",hover_color="#207A57",command=lambda selected_package=y:show_package_details(selected_package))
        details_btn.pack(side="right",padx=15,pady=10)
def search_page_action(search_input,results_frame):
    question=search_input.get().strip()
    if not question:
        return
    results=search_packages(question)
    show_search_page_results(results_frame,results)
def update_button(section):
    btn=ctk.CTkButton(section,text="Update Status",width=150,height=40,corner_radius=8,fg_color="#2878B5",hover_color="#1F6395",text_color="#FFFFFF",font=("Arial",13,"bold"))
    btn.pack(anchor="w",padx=25,pady=10)
    return btn
def update_status_window(table,all_packages_table,refresh_dashboard):
    option=table.selection()
    if not option:
        messagebox.showwarning("No Package Selected","Please Select a Package First!")
        return
    package_id=option[0]
    values=table.item(package_id,"values")
    tracking_code=values[0]
    current_status=values[3]
    win=ctk.CTkToplevel()
    win.title("Update Package Status")
    win.geometry("480x490")
    win.resizable(False,False)
    win.configure(fg_color="#F5F7F5")
    head=ctk.CTkFrame(win,fg_color="#173D32",corner_radius=12,height=85)
    head.pack(fill="x",padx=20,pady=(20,10))
    head.pack_propagate(False)
    title=ctk.CTkLabel(head,text="Package Status",font=("Arial",22,"bold"),text_color="#FFFFFF")
    title.pack(anchor="w",padx=20,pady=(15,0))
    subtitle=ctk.CTkLabel(head,text="Manage Your Package Delivery Progress",font=("Arial",12),text_color="#D8E8DF")
    subtitle.pack(anchor="w",padx=20)
    section=ctk.CTkFrame(win,fg_color="#FFFFFF",corner_radius=12)
    section.pack(fill="both",expand=True,padx=20,pady=10)
    current_title=ctk.CTkLabel(section,text="Current Package Status",font=("Arial",14,"bold"),text_color="#173D32")
    current_title.pack(anchor="w",padx=20,pady=(20,8))
    current_lbl=ctk.CTkLabel(section,text=current_status,font=("Arial",13,"bold"),text_color="#2878B5")
    current_lbl.pack(anchor="w",padx=20)
    new_title=ctk.CTkLabel(section,text="Choose New Status",font=("Arial",14,"bold"),text_color="#173D32")
    new_title.pack(anchor="w",padx=20,pady=(25,8))
    status=ctk.CTkOptionMenu(section,values=["Sent","In Transit","Delivered"],width=300,height=40,corner_radius=8,fg_color="#26966B",button_color="#207A57",button_hover_color="#173D32",dropdown_fg_color="#FFFFFF",dropdown_hover_color="#D8EDE2",dropdown_text_color="#173D32",text_color="#FFFFFF")
    status.set(current_status)
    status.pack(anchor="w",padx=20)
    guide=ctk.CTkLabel(section,text="Select The Latest Delivery Status",font=("Arial",11),text_color="#78867E")
    guide.pack(anchor="w",padx=20,pady=8)
    save_btn=ctk.CTkButton(section,text="Save Changes",width=300,height=42,corner_radius=8,fg_color="#26966B",hover_color="#207A57",text_color="#FFFFFF",font=("Arial",14,"bold"),command=lambda:save_status(win,table,all_packages_table,refresh_dashboard,package_id,tracking_code,status))
    save_btn.pack(pady=(15,20))
    win.grab_set() 
def save_status(win,tabe,all_packages_table,refresh_dashboard,package_id,tracking_code,status):
    new_status=status.get()
    result=update_package_status(tracking_code,new_status)
    if not result:
        messagebox.showerror("Update Failure","Couldn't Update Package Status!")
        return
    value=list(tabe.item(package_id,"values"))
    value[3]=new_status
    tabe.item(package_id,values=value)
    if all_packages_table.exists(package_id):
        all_packages_table.item(package_id,values=value)
    refresh_dashboard()
    win.destroy()
    messagebox.showinfo("Update Successful","Package Status Updated Successfully!")
def server_offline_page(master):
    page=ctk.CTkFrame(master,fg_color="#F5F7F5")
    icon=ctk.CTkLabel(page,text=" ⚠️ ",font=("Arial",65))
    icon.pack(pady=(100,15))
    title=ctk.CTkLabel(page,text="SERVER CONNECTION FAILED!",font=("Arial",25,"bold"),text_color="#C62828")
    title.pack(pady=10)
    description=ctk.CTkLabel(page,text="Unable To Connect To The Server.\nPlease Make Sure The Server is Runnuing",font=("Arial",14),text_color="#7B8780",justify="center")
    description.pack(pady=10)
    status=ctk.CTkLabel(page,text="• SERVER OFFLINE")
    status.pack(pady=15)
    retry_btn=ctk.CTkButton(page,text="Retry Connection",width=200,height=45,fg_color="#26966B",hover_color="#207A57",font=("Arial",14,"bold"))
    retry_btn.pack(pady=20)
    return page,retry_btn,status
def loading_page(win):
    page=ctk.CTkFrame(win,fg_color="#10251F",corner_radius=2)
    page.place(relx=0,rely=0,relwidth=1,relheight=1)
    title=ctk.CTkLabel(page,text="IRAN POST",font=("Arial",32,"bold"),text_color="#65D6A1")
    title.place(relx=0.5,rely=0.40,anchor="center")
    subtitle=ctk.CTkLabel(page,text="ADMINISTRATION",font=("Arial",18,"bold"),text_color="#FFFFFF")
    subtitle.place(relx=0.5,rely=0.47,anchor="center")
    message=ctk.CTkLabel(page,text="Connecting to Server...",font=("Arial",15),text_color="#A8C8B7")
    message.place(relx=0.5,rely=0.62,anchor="center")
    progress=ctk.CTkProgressBar(page,width=250,height=6,progress_color="#65D6A1",fg_color="#24483B",mode="indeterminate")
    progress.place(relx=0.5,rely=0.69,anchor="center")
    progress.start()
    return page,message,progress