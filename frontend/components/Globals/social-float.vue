<template>
  <div class="float-socials">
    <div v-if="ours" class="list-icons">
        <a v-for="social in $store.state.FootHead.social_network" :key="social.id+'social'" v-if="social.option == 'FB'" :href="social.link"  ><b-icon icon="facebook" aria-hidden="true"></b-icon></a>        
        <a v-for="social in $store.state.FootHead.social_network" :key="social.id+'social'" v-if="social.option == 'LK'" :href="social.link" ><b-icon icon="linkedin" aria-hidden="true"></b-icon></a>
        <a v-for="social in $store.state.FootHead.social_network" :key="social.id+'social'" v-if="social.option == 'TW'" :href="social.link" ><b-icon icon="twitter" aria-hidden="true"></b-icon></a>        
        
    </div>
    <div v-else :class="listIconsClass">
         <ShareNetwork
            network="facebook"
            :url="url"
            :title="titulo"                                       
            :quote="description"            
            class="socials ml-sm-3"
        >
            <b-icon icon="facebook" aria-hidden="true"></b-icon>
        </ShareNetwork>
        <ShareNetwork
            network="Twitter"
            :url="url"
            :title="titulo"
            :quote="description"            
            class="socials ml-sm-3"
        >
            <b-icon icon="twitter" aria-hidden="true"></b-icon>             
        </ShareNetwork>
        <ShareNetwork
            network="LinkedIn"
            :url="url"                    
            :description="description"  
            class="socials ml-sm-3"              
        >
            <img src="/images/linkedin.png" class="social-icon" alt="">
        </ShareNetwork>
        <ShareNetwork
            network="Telegram"
            :url="url"
            :title="titulo"                                       
            :quote="description"            
            class="socials ml-sm-3"
        >
            <img :src="telegramIcon" class="social-icon" alt="">
        </ShareNetwork>
        <ShareNetwork
            network="Messenger"
            :url="url"                                
            class="socials ml-sm-3 d-block d-lg-none"
            @open="open"
        >
            <img src="/images/messenger.png" class="social-icon" alt="">
        </ShareNetwork>
        <a      
        @click.prevent="openPopUp(`https://www.facebook.com/dialog/send?app_id=5303202981&display=popup&link=${url}%2F&redirect_uri=https%3A%2F%2Fstatic.addtoany.com%2Fmenu%2Fthanks.html%23url%3Dhttps%3A%2F%2Fgo4mktg.com%2Fcomo-escoger-una-agencia-para-tu-empresa%2F`)"              
        class="socials d-none d-lg-block ml-sm-3"                          
        >
            <img src="/images/messenger.png" class="social-icon" alt="">
        </a>
        
         <ShareNetwork
            network="Whatsapp"
            :url="url"
            :title="titulo"                                       
            :quote="description"            
            class="socials ml-sm-3"
        >
            <img src="/images/whatsapp.png" class="social-icon" alt="">
        </ShareNetwork>
    </div>
  </div>
</template>

<script>
export default {
    props:{
        ours:Boolean,
        titulo:String,
        url:String,        
        description:String,
        hashtags:String,
        socialmediaicons:Object
    },
    computed: {
        telegramIcon() {
            return this.socialmediaicons?.telegram_logo || '/images/telegram.png'; // Fallback to default image
        },
        listIconsClass() {
        // Dynamically set the class based on whether socialmediaicons is empty
        return this.socialmediaicons && Object.keys(this.socialmediaicons).length > 0
            ? 'list-icons custom'
            : 'list-icons';
        },
    },
    methods:{
        openPopUp(url){
            var popup = window.open(url, "_blank", "width=400,height=400,resizable=yes");
        }
    }
}
</script>

<style lang="scss" scoped>
.socials{
    cursor: pointer;
}
.float-socials{
    position: fixed;
    right:2%;
    top:15%;
    z-index: 20;
    
    @media screen and (max-width:600px){
        position:relative;
        top:0px;
        right:0;
        left:0;
        &.social-templates{
            top:30px;
        }
        &.event-social{
              top:-20px;
        }
        &.webinars-socials{
            top:0px;
            .list-icons{
                margin-top:5px!important;
            }            
        }
    }
    .list-icons{
        display: flex;
        flex-direction: column;         
        @media screen and (min-width:601px) and (max-width:900px) and (orientation:landscape){
            padding:0px 10px;
            margin-top:5px;
        }
        @media screen and (max-width:600px){
            flex-direction: row;
            justify-content: center;
            padding:0px 20px 10px;                        
        }
        @media screen and (min-width:501px) and (max-width:600px) and (orientation:landscape){
            margin-top:40px;
        }
        a{
            background-color:#4FC5E9;             
            font-size: 20px;
            border-radius: 12px 2px 12px 2px;
            margin-bottom:10px;
            text-align: center;
            padding: 3px 8px;
            width:30px;
            height:30px;
            transition: .2s all;
            @media screen and (min-width:768px){
                width:35px;
                height:35px;
            }
            @media screen and (min-width:601px) and (max-width:900px) and (orientation:landscape){
                font-size: 15px;
                padding:3px 5px;
            }
            @media screen and (max-width:600px){
                font-size: 15px;
                padding:4px 8px;
                max-width: 35px;  
                margin:0 8px;   
                width:33px;           
            }
            @media screen and (min-width:501px) and (max-width:600px) and (orientation:landscape){
                width: 33px;
                height: 30px;
            }
            svg{
                color:#001D85;
            }
            &:hover{
                transform: scale(.92);
            }
        }
    }
    .list-icons.custom {
        a {
            background-color: transparent !important; /* Remove background color */
            border-radius: 0 !important; /* Remove border radius */
            padding: 0 !important; /* Remove padding */
            img {
                width: 35px;
                height: 35px;
            }
        }
    }
    &.horizontal-icons{
        position:absolute;
        .list-icons{
            flex-direction: row;
            justify-content:flex-end;
            @media screen and (max-width:600px){
                justify-content: center;
            }
            padding:0px 20px;
            @media screen and (min-width:601px) and (max-width:900px) and (orientation:landscape){
                padding:0px 10px;
            }
            a{
                margin-right:5px;  
                @media screen and (min-width:601px) and (max-width:900px) and (orientation:landscape){
                    margin-right:5px;
                }              
            }
        }
    }
    &.news-socialmedia{
        position: absolute;
        top: 4%;
        right: 3%;
        @media screen and (min-width:1600px){
            right:15%;
        }
        @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){   
            top:3%;
        }
        @media screen and (min-width:601px) and (max-width:900px) and (orientation:landscape){
            position:relative;
            margin-top:15px!important;
            padding-top:0px!important;
            margin-bottom:0px!important;
            top: 0;
            left: 0;
            right: 0;
            margin: auto;
            justify-content: center;
            display: flex;
        }
        @media screen and (min-width:501px) and (max-width:600px) and (orientation:landscape){
            position:relative;
            margin-top:60px;
            margin-bottom: 10px!important;
        }
        @media screen and (max-width:500px){    
            right: 0;
            left: 0;
            position:relative;
            margin-top:34px;
            margin-bottom: -50px;
        }
        .list-icons{
            flex-direction: row;
            justify-content:flex-end;
            @media screen and (max-width:600px){
                justify-content: center;
            }
            padding:0px 20px;
            @media screen and (min-width:601px) and (max-width:900px) and (orientation:landscape){
                padding:0px 10px;
            }
            a{
                margin-right:5px;   
                @media screen and (min-width:601px) and (max-width:900px) and (orientation:landscape){
                    margin-right:5px;
                }             
            }
        }
    }
}
.social-icon{
    position: relative;
    bottom:2px;
    z-index: 20;
}
.float-socials.news-socialmedia.scrolled {
  position: fixed !important;
  top: 15%;
  right: 2%;
  z-index: 20;

  .list-icons{
    flex-direction: column !important;
  }
}
</style>