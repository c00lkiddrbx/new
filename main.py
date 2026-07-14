input.onButtonPressed(Button.A, function () {
    basic.showIcon(IconNames.Asleep)
    let nagranie = input.recordMic(5000)
    basic.showIcon(IconNames.Surprised)
    basic.pause(2000)
    basic.showIcon(IconNames.Happy)
    nagranie.play()
    basic.clearScreen()
})