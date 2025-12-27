# Authentication System for the web apps or mobile apps

# here we find only the end points for user register,user login and user verify.

# Any website or mobile app we can protect only based on the authentication so here I built this one

# user/register end point

  In this end point we store the users data into database but for our application there is two users.
  suppose if you want to increase the number of users you can modify the models code.
  Here we use the Relational database to store the our data and give some columns are primary key and indexing for fast reterival.

  The all above code is written based on FastAPI framework in python because this one is super cool and super fast.

  User enter the details and hit the end point if validation is correct then we store data into table.
  after successful registration we are moving to login page.


  # user/login

  # This end point is for login into your website here we do some authentication with  OTP.

  user enter the phone number and hit this end point with the help of third party service we will send the opt to user.

  Here main thing we comes to play that is the # Redis Cache because we have to store our otp for fast reterival. Redis wgive for time limit for expire the otp so it is main advantage for fast access.
  So send the cookie to the client because this in next end point user enter OTP but we want some key and so we send the cookie id.

  # user/verify

   user send the OTP only but client will send the cookie id so here we handle the things based on the Keys of the given cookie_id it will access value form redis cache.
   if the OTP is enterted within the time constraint we will give success to the user and aftet that we will navigate to next page and we generate the JWT for our authentication and authrization.
  
