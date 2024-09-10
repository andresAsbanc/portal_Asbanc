<template>
  <div class="bg-white-border glosary-border pdp">
      <div class="container mb-4">
          <h1 class="title mt-0 pl-5 pr-5 pl-sm-1 pr-sm-1">{{ politicas[0].name }}</h1>          
        <div class="accordion container pl-0 pr-0" role="tablist" :class="politicas[0].policy.length <=  5 ? 'space-blank pdp':''">
            <b-card v-for="politica in politicas[0].policy" :key="politica.id" no-body class="mb-1 accordion-card">
                <b-card-header header-tag="header" class="p-1" role="tab">
                    <b-button block v-b-toggle="`accordion-${politica.id}`" class="accordion-btn ml-sm-3 pl-sm-5 pr-sm-1">{{politica.name}}</b-button>
                </b-card-header>
                <b-collapse :id="`accordion-${politica.id}`"  role="tabpanel">
                    <b-card-body class="pt-0 pr-sm-0">                            
                        <b-card-text class="t-blue pl-sm-5 pr-sm-0" v-html="politica.content"></b-card-text>
                    </b-card-body>
                </b-collapse>
            </b-card>
        </div>                                                                                            
      </div>
	  <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>
</template>

<script>
import Whatsapp from '~/components/Globals/whatsapp.vue'
export default {
	components:{
		Whatsapp
    },
    data(){
        return{
            politicas: []            
        }
    },
    head() {            
      if(this.seo[0]){
            return {
            title: this.seo[0].seo_title,
            meta: [
            { charset: 'utf-8' },
            { name: 'viewport', content: 'width=device-width, initial-scale=1' },
            {
                hid: 'description',
                name: 'description',
                content: this.seo[0].seo_description
            },
            {
                hid: 'keywords',
                name: 'keywords',
                content: this.seo[0].seo_keyword
            },
            { hid: 'og:image', name: 'og:image', content: this.seo[0].seo_image }
            ],       
        }
      }
    },
    async asyncData({ $axios }) {  
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'POLITICS')      
        const politicas = await $axios.$get(`/private-policy/`)             
        const otherPages = await $axios.$get(`/other-pages/`)   
        return { politicas,otherPages, seo }
    },
}
</script>

<style lang="scss">
.no-border-btn{
    border-bottom:0!important;
}


</style>