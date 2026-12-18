document.getElementById('form_data').addEventListener('submit',async function(event){
	
	event.preventDefault();

	const name = document.getElementById('name').value;
	const email = document.getElementById('email').value;

	const nameError = document.getElementById('nameError');
	const emailError = document.getElementById('emailError');
	const message = document.getElementById('message');

	nameError.innerText = "";
	emailError.innerText = "";
	message.innerText = "";

	let isValid = true

	if (name == ""){
		nameError.innerText = "Name cannot be Empty";
		isValid = false;
	}
	if (email == ""){
		emailError.innerText = "Email cannot be Empty";
		isValid = false;
	}

	if(!isValid){
		return;
	}
	try{
		const response = await fetch('http://localhost:5000/submit',{
			method: 'POST',
			headers: {
				'Content-Type': 'application/json'
			},
			body: JSON.stringify({
				name: name,
				email: email
			})
		});
		const result = await response.json();
		console.log(result)
		if(response.ok){
			document.getElementById('form_data').reset();
		}
		//document.getElementById('message').innerText = result.message;
		window.location.href = "success.html";

	}catch (error){
		message.innerText = "Backend Connection Failed";
	}
});
