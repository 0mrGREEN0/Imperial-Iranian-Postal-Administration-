from ui import*
from client import*
import queue #!!
import threading #!!
def refresh_dashboard():
    update_status_cards(sent_lbl,transit_lbl,delivered_lbl)
def main():
    win=creat_window()
    loading,message,progress=loading_page(win)
    win.after(100,lambda:run_app(win,loading))
    win.mainloop()
def run_app(win,loading):
    pan=panned_window(win)
    sidebar=left_frame(pan)
    main_frame=right_frame(pan)
    offline_page,retry_btn,server_status=server_offline_page(main_frame)
    dashboard_page=ctk.CTkFrame(main_frame,fg_color="transparent")
    packages_page=ctk.CTkFrame(main_frame,fg_color="transparent")
    register_page=ctk.CTkFrame(main_frame,fg_color="transparent")
    search_page1=ctk.CTkFrame(main_frame,fg_color="transparent")
    dashboard_page.pack(fill="both",expand=True)
    header=main_header(dashboard_page)
    header_title(header)
    search,header_search_btn,clr_btn,result_frame=search_bar(header)
    stats_frame=status_frame(dashboard_page)
    global sent_lbl
    sent_lbl=status_card(stats_frame,"Sent Packages","0","#2878B5")
    global transit_lbl
    transit_lbl=status_card(stats_frame,"In Transit","0","#D18A21")
    global delivered_lbl
    delivered_lbl=status_card(stats_frame,"Delivered","0","#26966B")
    packages_section_frame=packages_section(dashboard_page)
    packages_title(packages_section_frame)
    table=packages_table(packages_section_frame)
    all_packages_section=packages_section(packages_page)
    all_packages_title(all_packages_section)
    all_packages_table=packages_table(all_packages_section)
    update_status_btn=update_button(all_packages_section)
    update_status_btn.configure(command=lambda:update_status_window(all_packages_table,all_packages_table,refresh_dashboard))
    delete_button(all_packages_section,all_packages_table,all_packages_table,refresh_dashboard)
    register_section_frame=register_section(register_page)
    search_frame,search_input,search_page_btn,search_results_frame=search_page_ui(search_page1)
    search_page_btn.configure(command=lambda:search_page_action(search_input,search_results_frame))
    search_input.bind("<Return>",lambda event:search_page_action(search_input,search_results_frame))
    register_title(register_section_frame)
    first_name,last_name,first_name_err,last_name_err=recipient_entery(register_section_frame)
    tracking,tracking_err=track_entry(register_section_frame)
    first_name.bind("<KeyRelease>",lambda event:first_name_err.configure(text=""))
    last_name.bind("<KeyRelease>",lambda event:last_name_err.configure(text=""))
    tracking.bind("<KeyRelease>",lambda event:tracking_err.configure(text=""))
    carrier=carrier_menu(register_section_frame)
    initial_status=menu_status(register_section_frame)
    message=ctk.CTkLabel(register_section_frame,text="",font=("Arial",13,"bold"))
    message.pack(pady=2)
    register_button(register_section_frame,first_name,last_name,tracking,carrier,initial_status,table,all_packages_table,refresh_dashboard,first_name_err,last_name_err,tracking_err,message)
    no_results,query_lbl,back_btn=creat_no_result(main_frame)
    pages=[dashboard_page,packages_page,register_page,search_page1,no_results,offline_page]
    header_search_btn.configure(command=lambda:search_action(search,query_lbl,pages,no_results,dashboard_page,result_frame))
    back_btn.configure(command=lambda:switch_page(dashboard_page,pages))
    sidebar_title(sidebar)
    dashboard_btn,packages_btn,register_btn,search_btn=sidebar_buttons(sidebar)
    dashboard_btn.configure(command=lambda:(switch_page(dashboard_page,pages),activated_button(dashboard_btn,buttons)))
    packages_btn.configure(command=lambda:(switch_page(packages_page,pages),activated_button(packages_btn,buttons)))
    register_btn.configure(command=lambda:(switch_page(register_page,pages),activated_button(register_btn,buttons)))
    search_btn.configure(command=lambda:(switch_page(search_page1,pages),activated_button(search_btn,buttons)))
    buttons=[dashboard_btn,packages_btn,register_btn,search_btn]
    retry_btn.configure(command=lambda:retry_server(dashboard_page,offline_page,pages,buttons,server_status,table,all_packages_table))
    loading.lift()#!!
    result_queue=queue.Queue()#!!
    worker=threading.Thread(target=check_server_worker,args=(result_queue,),daemon=True)#!!
    worker.start()#!!
    win.after(100,lambda:end_start_up(win,loading,result_queue,dashboard_page,offline_page,pages,buttons,server_status,table,all_packages_table))#!!
def switch_page(new,pages):
    for i in pages:
        i.pack_forget()
    new.pack(fill="both",expand=True)
def search_action(search,question_lbl,pages,no_results_page,dashboard_page,result_frame):
    question=search.get().strip()
    if not question:
        return
    results=search_packages(question)
    if not results:
        question_lbl.configure(text=f"No Results Found For {question}")
        result_frame.pack_forget()
        switch_page(no_results_page,pages)
    elif len(results)==1:
        result_frame.pack_forget()
        show_package_details(results[0])
    else:
        switch_page(dashboard_page,pages)
        show_search_results(result_frame,results)
def refresh_all_data(table,all_package_table):
    for i in table.get_children():
        table.delete(i)
    for y in all_package_table.get_children():
        all_package_table.delete(y)
    load_table_data(table)
    load_table_data(all_package_table)
    refresh_dashboard()
def retry_server(dashboard_page,offline_page,pages,buttons,status,table,all_packages_table):
    if check_server():
        refresh_all_data(table,all_packages_table)
        for i in buttons:
            i.configure(state="normal")
        switch_page(dashboard_page,pages)
    else:
        status.configure(text="• SERVER OFFLINE",text_color="#C62828")
def monitor_server(win,dashboard_page,offline_page,pages,buttons,status,table,all_packages_table):
    if check_server():
        if offline_page.winfo_ismapped():
            refresh_all_data(table,all_packages_table)
            for i in buttons:
                i.configure(state="normal")
            switch_page(dashboard_page,pages)
    else:
        if not offline_page.winfo_ismapped():
            switch_page(offline_page,pages)
            for y in buttons:
                y.configure(state="disabled")
            status.configure(text="• SERVER OFFLINE",text_color="#C62828")
    win.after(5000,lambda:monitor_server(win,dashboard_page,offline_page,pages,buttons,status,table,all_packages_table))
def check_server_worker(result_queue): #!!
    result=check_server() #!!
    result_queue.put(result) #!!
def end_start_up(win,loading,result_queue,dashboard_page,offline_page,pages,buttons,status,table,all_packages_table): #!!
    try:#!!
        connected=result_queue.get_nowait()#!!
    except queue.Empty:#!!
        win.after(100,lambda:end_start_up(win,loading,result_queue,dashboard_page,offline_page,pages,buttons,status,table,all_packages_table))#!!
        return#!!
    if connected:#!!
        refresh_all_data(table,all_packages_table)#!!
        offline_page.pack_forget()#!!
    else:#!!
        switch_page(offline_page,pages)#!!
        status.configure(text="• SERVER OFFLINE",text_color="#C62828")#!!
        for i in buttons:#!!
            i.configure(state="disabled")#!!
    loading.destroy()#!!
    win.after(5000,lambda:monitor_server(win,dashboard_page,offline_page,pages,buttons,status,table,all_packages_table))#!!
if __name__=="__main__":
    main()