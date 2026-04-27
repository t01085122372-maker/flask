from flask import Flask, render_template, request, redirect, url_for
from gpiozero import LED

app = Flask(__name__)

# GPIO 21번 핀에 연결된 LED 설정
red_led = LED(21)

@app.route('/')
def home():
    # 현재 LED의 상태(on/off)를 확인하여 웹 페이지에 전달할 수 있습니다.
    status = "ON" if red_led.is_lit else "OFF"
    return render_template("index.html", status=status)

@app.route('/data', methods=['POST'])
def data():
    # HTML 폼에서 'led' 키값으로 전달된 데이터 추출
    mode = request.form.get('led')
    
    if mode == 'on':
        red_led.on()
    elif mode == 'off':
        red_led.off()
    
    # 처리 후 home 함수를 직접 호출하는 대신 redirect를 사용하여 
    # 브라우저의 주소창을 '/'로 유지하고 새로고침 시 중복 요청을 방지함
    return redirect(url_for('home'))

if __name__ == "__main__":
    # 포트 80은 관리자 권한이 필요할 수 있으므로 상황에 따라 5000번 등으로 변경 가능합니다.
    # debug=True를 설정하면 코드 수정 시 서버가 자동으로 재시작되어 편리합니다.
    app.run(host="0.0.0.0", port=80, debug=True)