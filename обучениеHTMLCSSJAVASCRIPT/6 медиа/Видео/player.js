function initiate() {
    maxim=500;
    media=document.getElementById('media');
    play=document.getElementById('play');


    play.addEventListener('click', push, false);

}


function push() {
    if (!media.paused && !media.ended) {
        media.pause();
        play.innerHTML='Play';
        window.clearInterval(loop);
    } else {
        media.play();
        play.innerHTML='Pause';
        loop=setInterval(status, 1000);
    }



}
window.addEventListener('load', initiate,false)