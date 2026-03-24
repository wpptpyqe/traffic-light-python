#gpiozero 라이브러리에서 LED 클래스를 가져온다.
#LED 클래스는 GPIO 핀에 연결된 LED를 객체로 만든다
from gpiozero import LED

#time 라이브러리에서 sleep 함수를 가져온다.
#sleep 함수란 프로그램 실행 중 지정한 시간만큼 기다리게 하는 함수이다.
#LED가 켜져 있는 시간을 조절할 때 사용한다.
from time import sleep

#GPIO 2번 핀에 연결된 LED를 빨간색 자동차 신호등으로 사용한다.
#LED 형식으로 객체를 생성하면 해당 핀이 출력 모드로 설정된다.
carLedRed = LED(2)

#GPIO 3번 핀에 연결된 LED를 노란색 자동차 신호등으로 사용한다.
carLedYellow = LED(3)

#GPIO 4번 핀에 연결된 LED를 초록색 자동차 신호등으로 사용한다.
carLedGreen = LED(4)

#GPIO 20번 핀에 연결된 LED를 보행자용 빨간 신호등으로 사용한다.
humanLedRed = LED(20)

#GPIO 21번 핀에 연결된 LED를 보행자용 초록 신호등으로 사용한다.
humanLedGreen = LED(21)


#while True는 무한반복을 의미한다.
#신호등은 계속 동작해야 하므로 반복문을 사용하여 프로그램이 종료되지 않도록 한다.
while True:

    #자동차 신호등 초록불 켜진다
    #on()함수는 해당 GPIO 핀을 HIGH 상태로 만들어 LED를 켜는 명령이다.
    carLedGreen.on()

    #보행자 신호등 빨간불 켜진다
    humanLedRed.on()

    #sleep(3)은 현재 상태를 3초 동안 유지하도록 하는 명령이다.
    #초록불과 빨간불 상태를 3초 동안 유지한다.
    sleep(3)

    #자동차 초록불 꺼진다.
    #off()함수는 GPIO 핀을 LOW 상태로 만들어 LED를 끄는 명령이다.
    carLedGreen.off()

    #보행자 빨간불 꺼진다.
    humanLedRed.off()

    #자동차 노란불 켜진다
    carLedYellow.on()

    #노란불을 1초 동안 유지한다.
    sleep(1)

    #자동차 노란불 꺼진다.
    carLedYellow.off()

    #자동차 빨간불 켜진다.
    carLedRed.on()

    #보행자 초록불 켜진다.
    humanLedGreen.on()

    #빨간불 / 초록불 상태를 3초 유지한다.
    sleep(3)

    #자동차 빨간불 꺼진다.
    carLedRed.off()

    #보행자 초록불 꺼진다.
    humanLedGreen.off()
