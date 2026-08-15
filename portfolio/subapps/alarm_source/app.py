from flask import Flask, render_template, request, jsonify
import threading
import time
import datetime

app = Flask(__name__)

# Countdown alarm function (runs in background)
def countdown_alarm(total_seconds):
    while total_seconds > 0:
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        print(f"Time Remaining: {minutes:02d}:{seconds:02d}")
        time.sleep(1)
        total_seconds -= 1
    print("Countdown alarm done!")

# Clock alarm function (runs in background)
def clock_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}. Waiting...")
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")
        if current_time == alarm_time:
            print("Clock alarm done!")
            break
        time.sleep(1)

# Serve HTML page
@app.route('/')
def alarm():
    return render_template('alarm.html')

# Start countdown alarm
@app.route('/set_countdown', methods=['POST'])
def set_countdown():
    total_seconds = int(request.form['seconds'])
    threading.Thread(target=countdown_alarm, args=(total_seconds,)).start()
    return jsonify({"status": "Countdown alarm started"})

# Start clock alarm
@app.route('/set_clock', methods=['POST'])
def set_clock():
    alarm_time = request.form['time']
    threading.Thread(target=clock_alarm, args=(alarm_time,)).start()
    return jsonify({"status": "Clock alarm started"})

if __name__ == '__main__':
    app.run(debug=True)