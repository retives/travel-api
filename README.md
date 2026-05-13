# Travel API
# 1. Prerequisites
Make sure you have installed:
- Docker
- Docker Compose
# 2. Launch
To launch the app navigate to the project root and run </br>
`docker-compose up --build`</br>
Which will build the python environment, migrating the database and launching the app.
# 3. Access the API
To view the API documentation (Swagger UI) navigate to</br> 
`http://localhost:8000/api/docs`</br>
To access the endpoints you have to cerate an account via </br>
`docker-compose exec web python manage.py createsuperuser`</br>
Use those credentials to interact with the API.

*Note:* Here's the Secret key for testing: `2iu)ot#o-z5%x!75xfvg+dg818+x4#ho#bd=_^wft777iiww@9`.</br>
Put it in the .env file in the project root. 