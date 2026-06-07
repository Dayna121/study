function showalert(){alert('Щелчок мышки!');}
    function showalert_over(){alert('Наведение мышки!');}
    function clickme(){
        document.getElementsByTagName('p')[0].onclick=showalert;
        document.getElementById('over').onmouseover=showalert_over;
    }
    window.onload=clickme;