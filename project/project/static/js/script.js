document.getElementById('myButton').onclick = myFunction;

function myFunction() {
//theDate= new Date();

//  alert('HELLO!');
//document.write('<p>Hello</p>');
//document.write('<p>'+ theDate.getDate() + "." +(theDate.getMonth()+1) + '</p>');
const p = document.createElement('p'); // Создаём новый элемент
p.textContent = 'Новый текст';
document.body.appendChild(p);
}