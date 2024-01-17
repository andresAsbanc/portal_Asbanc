<template>
  <div class="error-404 pt-5 pb-5">
      <div class="error-content d-flex flex-column justify-content-center mt-5 mb-5">
        <img class="t404" src="/images/404.svg" alt="">
        <h3>¡Ups!</h3>
        <p>Lo sentimos, pero esta página no esta disponible</p>
        <nuxt-link to="/" class="btn btn-global btn-blue go-back">Volver al inicio</nuxt-link>
        <nuxt-link to="/contacto" class="contact-btn">Contáctanos</nuxt-link>
      </div>
  </div>
</template>

<script>
export default {

}
</script>

<style lang="scss">
.error-404{  
  background-color: white;
  width:100%;
  height:100%;
  display:flex;
  justify-content: center;
  position:relative;
  &:before{
    content:'';
    background-image:url('/images/abstract_bacground.svg');
    background-size: cover;
    position: absolute;
    top: 0px;
    right: 0px;
    bottom: 0px;
    left: 0px;
    opacity: 0.25;
  }
  .error-content{
    position:relative;
    z-index: 10;
    text-align: center;
    h3{
      color:#F142AF;
    }
    p{
      color:#001D85;
      font-weight: 600;
      font-size: 20px;
      padding:0px 25px;
      margin-bottom: 25px;
      @media screen and (max-width:600px) {
        margin-bottom: 40px;
        padding:0px 45px;
      }
    }
    .go-back{            
      max-width:170px;
      height:55px;
      display:flex;
      align-items: center;
      align-self: center;
      @media screen and (min-width:500px)  and (max-width:900px) and (orientation:landscape){
        margin-bottom: 15px!important;
      }
      @media screen and (max-width:500px) {
        margin-bottom: 30px;
      }
    }
    .t404{
      max-width: 490px;
      width:100%;
      padding:0px 20px;
      @media screen and (max-width:500px) {
        width:90%;
        margin:auto;
      }
    }
    .contact-btn{
      margin-top:5px;
      color:#001D85;
      opacity: .7;
      text-decoration: underline;
      font-weight: 600;
    }
  }
}
</style>