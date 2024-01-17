<template>
  <div>
      <a :href="url" target="blank" class="whatsapp-box">
        <img src="/images/whatsapp.svg" alt=""> 
      </a>
  </div>
</template>

<script>
export default {
    props:{
        url:String
    }
}
</script>

<style lang="scss" scoped>
    .whatsapp-box{
        background-color:#1BD741;
        border-radius: 30px 0px 0px 10px;
        width:70px;
        height: 70px;
        position: fixed;
        right: 0;
        top:20%;
        z-index: 100;
        @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
            top:15%;
        }
        img{
            width:40px;
            height: 40px;
            position: relative;
            left: 20px;
            top: 15px;
        }
        @media screen and (max-width:600px){
            width: 50px;
            height:45px;
            border-radius: 20px 0px 0px 5px;            
            img{
                width:23px;
                height:23px;
                top:8px;
                left:15px;
            }
        }
    }
</style>