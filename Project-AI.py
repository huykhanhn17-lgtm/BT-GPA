from customtkinter import*
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from PIL import Image

# UI
app = CTk()
set_appearance_mode("dark")
app.title("Dự đoán GPA sinh viên")
app.geometry("600x700")
logo_image = CTkImage(
    light_image=Image.open("logo.png"),
    dark_image=Image.open("logo.png"),
    size=(120, 120)
)
logo_label = CTkLabel(
    app,
    image=logo_image,
    text=""
)
logo_label.pack(pady=(20,10))
title = CTkLabel(
    app,
    text="🎓 GPA PREDICTOR",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)
def predict():
    namhoc = nam_map[in1.get()]

    somon_value = in2.get()
    if somon_value == ">10":
        somon = 11
    else:
        somon = int(somon_value)
    attendance = attendance_map[in3.get()]
    tuhoc = tuhoc_map[in4.get()]
    nhom = nhom_map[in5.get()]
    club = club_map[in6.get()]
    parttime = parttime_map[in7.get()]
    sleep = sleep_map[in8.get()]
    mxh = mxh_map[in9.get()]
    new_student = [[namhoc,somon,attendance,tuhoc,nhom,club,parttime,sleep,mxh]]
    predicted_gpa = model.predict(new_student)
    result_label.configure(
        text=f"Predicted GPA: {predicted_gpa[0]:.2f}"
    )
nam_map = {"Năm 1":1,"Năm 2":2,"Năm 3":3,"Năm 4":4}
attendance_map = {"Hiếm khi (Dưới 30%)":1,"Thỉnh thoảng (30% - 60%)":2,"Thường xuyên (60% - 90%)":3,"Luôn luôn (Trên 90%)":4}
tuhoc_map = {"Ít hơn 7 giờ/tuần (Dưới 1 giờ/ngày)":1,"7 - 14 giờ/tuần (Khoảng 1 - 2 giờ/ngày)":2,"15 - 21 giờ/tuần (Khoảng 2 - 3 giờ/ngày)":3,
             "22 - 28 giờ/tuần (Khoảng 3 - 4 giờ/ngày)":4,"Trên 28 giờ/tuần (Trên 4 giờ/ngày)":5}
nhom_map = {"Nghiên cứu một mình":1,"Thảo luận cùng nhóm":0}
club_map = {"Có":1,"Không":0}
parttime_map = {"Có":1,"Không":0}
sleep_map = {"Dưới 5 giờ":1,"5 - 6 giờ":2,"6 - 7 giờ":3,"7 - 8 giờ":4,"Trên 8 giờ":5}
mxh_map = {"Dưới 1 giờ":1,"1 - 3 giờ":2,"3 - 5 giờ":3,"5 - 7 giờ":4,"Trên 7 giờ":5}

main_frame = CTkFrame(app)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

left_frame = CTkScrollableFrame(main_frame)
left_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
CTkLabel(left_frame, text="Thông tin sinh viên", font=("Arial", 20, "bold")).pack(pady=15)

CTkLabel(left_frame, text="Năm học").pack(anchor="w", padx=20)
in1 = CTkOptionMenu(left_frame,values=list(nam_map.keys()))
in1.pack(fill="x", padx=20, pady=5)
CTkLabel(left_frame, text="Số môn học").pack(anchor="w", padx=20)
in2 = CTkOptionMenu(left_frame,values=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", ">10"])
in2.pack(fill="x", padx=20, pady=5)
CTkLabel(left_frame, text="Mức độ điểm danh").pack(anchor="w", padx=20)
in3 = CTkOptionMenu(left_frame,values=list(attendance_map.keys()))
in3.pack(fill="x", padx=20, pady=5)
CTkLabel(left_frame, text="Số giờ tự học").pack(anchor="w", padx=20)
in4 = CTkOptionMenu(left_frame,values=list(tuhoc_map.keys()))
in4.pack(fill="x",padx=20,pady=5)
CTkLabel(left_frame, text="Loại nghiên cứu").pack(anchor="w", padx=20)
in5 = CTkOptionMenu(left_frame,values=list(nhom_map.keys()))
in5.pack(fill="x",padx=20,pady=5)
CTkLabel(left_frame, text="Club").pack(anchor="w", padx=20)
in6 = CTkOptionMenu(left_frame,values=list(club_map.keys()))
in6.pack(fill="x",padx=20,pady=5)
CTkLabel(left_frame, text="Công việc part-time").pack(anchor="w", padx=20)
in7 = CTkOptionMenu(left_frame,values=list(parttime_map.keys()))
in7.pack(fill="x",padx=20,pady=5)
CTkLabel(left_frame, text="Số giờ ngủ").pack(anchor="w", padx=20)
in8 = CTkOptionMenu(left_frame,values=list(sleep_map.keys()))
in8.pack(fill="x",padx=20,pady=5)
CTkLabel(left_frame, text="Số giờ trên MXH").pack(anchor="w", padx=20)
in9 = CTkOptionMenu(left_frame,values=list(mxh_map.keys()))
in9.pack(fill="x",padx=20,pady=5)
button = CTkButton(app,text="Predict",command=predict)
button.pack(padx=20,pady=5)
result_label = CTkLabel(app, text="")
result_label.pack()

# ML
data = pd.read_csv("DATA.csv",encoding="cp1258",sep=";")
data.columns = [
    "tgian",
    "namhoc",
    "somon",
    "attendance",
    "tuhoc",
    "nhom",
    "club",
    "parttime",
    "sleep",
    "mxh",
    "gpa"]
data = data.drop("tgian", axis=1)
data["namhoc"] = data["namhoc"].map({
    "Nam 1": 1,
    "Nam 2": 2,
    "Nam 3": 3,
    "Nam 4": 4})
data["attendance"] = data["attendance"].map({
    "Luôn luôn (Trên 90%)": 4,
    "Thu?ng xuyên (60% - 90%)": 3,
    "Th?nh tho?ng (30% - 60%)": 2,
    "Hi?m khi (Du?i 30%)": 1})
data["tuhoc"] = data["tuhoc"].map({
    "Ít hon 7 gi?/tu?n (Du?i 1 gi?/ngày)": 1,
    "7 - 14 gi?/tu?n (Kho?ng 1 - 2 gi?/ngày)": 2,
    "15 - 21 gi?/tu?n (Kho?ng 2 - 3 gi?/ngày)": 3,
    "22 - 28 gi?/tu?n (Kho?ng 3 - 4 gi?/ngày)": 4,
    "Trên 28 gi?/tu?n (Trên 4 gi?/ngày)": 5})
data["nhom"] = data["nhom"].map({
    "Nghiên c?u m?t ḿnh": 1,
    "Th?o lu?n cùng nhóm": 0})
data["club"] = data["club"].map({
    "Có": 1,
    "Không": 0})
data["parttime"] = data["parttime"].map({
    "Có": 1,
    "Không": 0})
data["sleep"] = data["sleep"].map({
    "Du?i 5 gi?": 1,
    "5 - 6 gi?": 2,
    "6 - 7 gi?": 3,
    "7 - 8 gi?": 4,
    "Trên 8 gi?": 5})
data["mxh"] = data["mxh"].map({
    "Du?i 1 gi?": 1,
    "1 - 3 gi?": 2,
    "3 - 5 gi?": 3,
    "5 - 7 gi?": 4,
    "Trên 7 gi?": 5})
data["somon"] = data["somon"].replace({">10": 11}).astype(int)
data["gpa"] = data["gpa"].str.replace(",", ".").astype(float)
data = data.dropna()
x = data.drop("gpa", axis=1)
y = data["gpa"]
x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42)
model = LinearRegression()
model.fit(x_train, y_train)
print("Train Score:", model.score(x_train, y_train))
print("Test Score:", model.score(x_test, y_test))
y_pred = model.predict(x_test)
app.mainloop()