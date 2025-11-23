import threading
import tkinter as tk
from fastapi import FastAPI , Request
from fastapi.responses import Response, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

current_coord = {"lat": 37.5665, "lng": 126.9780}
current_progress = {"percent": 75}
current_goal = {"goal": "A동 정문"}
current_receiver = {"name": "수신자 이름"}

@app.post("/set_goal")
async def set_goal(request: Request):
    data = await request.json()
    goal = data.get("goal")
    if goal:
        current_goal["goal"] = goal
        print(f"목표 갱신(버튼): {goal}")
        return Response(status_code=204)
    return JSONResponse({"detail": "goal 값이 필요합니다."}, status_code=400)


@app.post("/button2")
async def button2():
    print("추가 버튼 2 눌림")
    return Response(status_code=204)

@app.post("/receiver")
async def receiver():
    print("수신자 버튼 눌림")
    return Response(status_code=204)

@app.get("/coord")
async def get_coord():
    return JSONResponse(current_coord)

@app.get("/progress")
async def get_progress():
    return JSONResponse(current_progress)

@app.get("/goal")
async def get_goal():
    return JSONResponse(current_goal)

@app.post("/stop")
async def stop():
    print("차량 정지 명령 수신")
    # TODO: 여기서 ROS2 토픽 publish / 시리얼 전송 등으로 실제 정지 명령 연동
    return Response(status_code=204)

@app.post("/start")
async def start():
    print("차량 출발 명령 수신")
    # TODO: 여기서 실제 출발 명령 연동
    return Response(status_code=204)

@app.get("/receiver_name")
async def get_receiver_name():
    return JSONResponse(current_receiver)

def coord_input_ui():
    def update_coord():
        try:
            lat = float(lat_entry.get())
            lng = float(lng_entry.get())
            current_coord["lat"] = lat
            current_coord["lng"] = lng
            status_label.config(text=f"좌표 갱신: {lat}, {lng}", fg="green")
        except Exception as e:
            status_label.config(text="잘못된 입력입니다.", fg="red")
    def update_progress():
        try:
            percent = int(progress_entry.get())
            if not (0 <= percent <= 100):
                raise ValueError
            current_progress["percent"] = percent
            progress_status_label.config(text=f"진행률 갱신: {percent}%", fg="green")
        except Exception as e:
            progress_status_label.config(text="0~100 사이 정수로 입력", fg="red")
    def update_goal():
        goal = goal_entry.get()
        current_goal["goal"] = goal
        goal_status_label.config(text=f"목표 갱신: {goal}", fg="green")
    def update_receiver():
        name = receiver_entry.get()
        current_receiver["name"] = name
        receiver_status_label.config(text=f"수신자 이름 갱신: {name}", fg="green")

    root = tk.Tk()
    root.title("좌표/진행률/목표 입력")
    tk.Label(root, text="위도(lat):").grid(row=0, column=0)
    lat_entry = tk.Entry(root)
    lat_entry.grid(row=0, column=1)
    tk.Label(root, text="경도(lng):").grid(row=1, column=0)
    lng_entry = tk.Entry(root)
    lng_entry.grid(row=1, column=1)
    submit_btn = tk.Button(root, text="좌표 갱신", command=update_coord)
    submit_btn.grid(row=2, column=0, columnspan=2, pady=5)
    status_label = tk.Label(root, text="")
    status_label.grid(row=3, column=0, columnspan=2)

    tk.Label(root, text="진행률(%):").grid(row=4, column=0)
    progress_entry = tk.Entry(root)
    progress_entry.grid(row=4, column=1)
    progress_btn = tk.Button(root, text="진행률 갱신", command=update_progress)
    progress_btn.grid(row=5, column=0, columnspan=2, pady=5)
    progress_status_label = tk.Label(root, text="")
    progress_status_label.grid(row=6, column=0, columnspan=2)

    tk.Label(root, text="목표 도착지:").grid(row=7, column=0)
    goal_entry = tk.Entry(root)
    goal_entry.grid(row=7, column=1)
    goal_btn = tk.Button(root, text="목표 갱신", command=update_goal)
    goal_btn.grid(row=8, column=0, columnspan=2, pady=5)
    goal_status_label = tk.Label(root, text="")
    goal_status_label.grid(row=9, column=0, columnspan=2)

    tk.Label(root, text="수신자 이름:").grid(row=10, column=0)
    receiver_entry = tk.Entry(root)
    receiver_entry.grid(row=10, column=1)
    receiver_btn = tk.Button(root, text="수신자 갱신", command=update_receiver)
    receiver_btn.grid(row=11, column=0, columnspan=2, pady=5)
    receiver_status_label = tk.Label(root, text="")
    receiver_status_label.grid(row=12, column=0, columnspan=2)

    root.mainloop()

threading.Thread(target=coord_input_ui, daemon=True).start()

app.mount("/", StaticFiles(directory=".", html=True), name="static")