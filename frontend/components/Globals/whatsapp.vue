<template>
    <div class="whatsapp-container">
      <div class="whatsapp-icon">
        <a :href="url" target="_blank">
          <img src="/images/whatsapp.svg" alt="WhatsApp">
        </a>
      </div>
      <div class="whatsapp-text">
        <a :href="url" target="_blank">
          ¿TE AYUDO?
        </a>
      </div>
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
.whatsapp-container {
    position: fixed;
    right: 0;
    top: 20%;
    z-index: 100;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.whatsapp-icon {
    background-color: #18b040;
    border-radius: 50%;
    width: 70px;
    height: 70px;
    display: flex;
    justify-content: center;
    align-items: center;
    margin-bottom: 5px;
}

.whatsapp-icon img {
    width: 40px;
    height: 40px;
}

.whatsapp-text {
    background-color: white;
    border: 1px solid #18b040;
    border-radius: 30px;
    padding: 2px 10px;
    color: #18b040;
    font-family: Arial, sans-serif;
    font-weight: bold;
    text-decoration: none;
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: -15px;
}

.whatsapp-text a {
    color: #18b040;
    text-decoration: none;
    font-size: 16px;
}

@media screen and (max-width: 600px) {
    .whatsapp-icon {
        width: 60px;
        height: 60px;
    }

    .whatsapp-icon img {
        width: 32px;
        height: 32px;
    }

    .whatsapp-text {
        padding: 2px 10px;
        font-size: 12px;
        margin-top: -14px;

        a {
            font-size: 12px;
        }
    }
}
</style>
