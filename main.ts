input.onButtonPressed(Button.A, function on_button_pressed_a() {
    music.setVolume(255)
    record.startRecording(record.BlockingState.Blocking)
    basic.pause(5000)
    record.playAudio(record.BlockingState.Blocking)
})
