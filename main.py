from machine import Pin
from time import sleep

# Pin definitions (adjust to your connections)
pins = [Pin(15, Pin.OUT), Pin(2, Pin.OUT), Pin(5, Pin.OUT), Pin(4, Pin.OUT)]
botao = Pin(35,Pin.IN, Pin.PULL_UP)

def set_step(a, b, c, d):
    pins[0].value(a)
    pins[1].value(b)
    pins[2].value(c)
    pins[3].value(d)


# 1) Wave drive (1 bobina ligada por vez)
wave_seq = [
    (1,0,0,0),
    (0,1,0,0),
    (0,0,1,0),
    (0,0,0,1)
]

# 2) Full step (2 bobinas ligadas por vez)
# full_seq = [
#     (1,1,0,0),
#     (0,1,1,0),
#     (0,0,1,1),
#     (1,0,0,1)
# ]

def run(seq, steps, delay, reverse=False):
    order = list(seq)
    if reverse:
        order = list(reversed(order))
    for _ in range(steps):
        for s in order:
            set_step(*s)
            sleep(delay)

def stop():
    set_step(0,0,0,0)

# print("Teste motor passo a passo - ULN2003")

while True:
    if botao.value() == 1:
        #print("Wave - horario")
        run(wave_seq, steps=1, delay=0.002, reverse=True)
        stop()
    # else:
    #     run(wave_seq, steps=1, delay=0.002, reverse=True)
    # sleep(0.1)

    # print("Wave - anti-horario")
    # run(wave_seq, steps=100, delay=0.004, reverse=True)
    # stop()
    # sleep(1)

    # print("Full - horario")
    # run(full_seq, steps=100, delay=0.004, reverse=False)
    # stop()
    # sleep(1)

    # print("Full - anti-horario")
    # run(full_seq, steps=100, delay=0.004, reverse=True)
    # stop()
    # sleep(2)
