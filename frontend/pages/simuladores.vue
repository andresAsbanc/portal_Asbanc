<template>
  <div class="bg-white-border glosary-border">
      <div class="container mb-4 pl-md-5 pr-md-5">
          <h1 class="title mt-0">{{otherPages[0].re_title}}</h1>
          <p class="t-blue text-center font-weight-bold long-description">{{otherPages[0].re_description}}</p>
        <div class="accordion container mt-4 pl-0 pr-0 pl-sm-2 pr-sm-2" :class="simuladores.length < 4 ? 'space-blank':''"  role="tablist">
            <b-card v-for="simulador in simuladores" :key="simulador.id" no-body class="mb-1 border-0 accordion-card">                
                <b-card-header header-tag="header" class="p-1" role="tab">
                    <b-button block v-b-toggle="`accordion-${simulador.id}`" class="accordion-btn simulador-btn no-border-btn short-plus">{{simulador.name}}</b-button>
                </b-card-header>
                <b-collapse :id="`accordion-${simulador.id}`"  accordion="my-accordion" role="tabpanel">
                    <b-card-body class="simuladores-body">                            
                        <b-card-text class="row mt-2 mt-lg-1">
                            <a v-for="lista in simulador.simulations" :key="lista.id" target="blank" :href="lista.link" class="col-12 col-sm-6 col-lg-4 simulador row">
                                <span><small></small></span><p>{{lista.name}}</p>
                            </a>                            
                        </b-card-text>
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
    async asyncData({ $axios }) {                  
        const simuladores = await $axios.$get(`/rate-simulation/`)             
        const otherPages = await $axios.$get(`/other-pages/`)
        const seos = await $axios.$get(`/seo/`)  
        const seo  = seos.filter((seo) => seo.origin == 'SIMULATION') 
        return { simuladores,otherPages, seo }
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
    data(){
        return{
            simuladores: [
                {
                    id: 1,
                  section: "Azteca Perú",
                  content:[
                   {
                        id:1,       
                        url:'https://google.com',
                        title:'Crédito personal'
                   },
                    {
                        id:2,
                        url:'https://google.com',
                        title:'Tarjeta de credito clásica'
                   },
                    {
                        id:3,       
                        url:'https://google.com',
                        title:'Crédito hipotecario'
                   },
                    {
                        id:4,       
                        url:'https://google.com',
                        title:'Crédito vehicular'
                   },
                    {
                        id:5,       
                        url:'https://google.com',
                        title:'Ahorro clasico'
                   }
                  ],
                  my_order: 1,
                  webinar: 3
                },
                {
                  id: 2,
                  section: "Banco continental",
                   content:[
                   {
                        id:1,       
                        url:'https://google.com',
                        title:'Crédito personal'
                   },
                    {
                        id:2,
                        url:'https://google.com',
                        title:'Tarjeta de credito clásica'
                   },
                    {
                        id:3,       
                        url:'https://google.com',
                        title:'Crédito hipotecario'
                   },
                    {
                        id:4,       
                        url:'https://google.com',
                        title:'Crédito vehicular'
                   },
                    {
                        id:5,       
                        url:'https://google.com',
                        title:'Ahorro clasico'
                   }
                  ],
                  my_order: 2,
                  webinar: 3
                },
                {
                id: 3,
                  section: "Banco de Crédito",
                   content:[
                   {
                        id:1,       
                        url:'https://google.com',
                        title:'Crédito personal'
                   },
                    {
                        id:2,
                        url:'https://google.com',
                        title:'Tarjeta de credito clásica'
                   },
                    {
                        id:3,       
                        url:'https://google.com',
                        title:'Crédito hipotecario'
                   },
                    {
                        id:4,       
                        url:'https://google.com',
                        title:'Crédito vehicular'
                   },
                    {
                        id:5,       
                        url:'https://google.com',
                        title:'Ahorro clasico'
                   }
                  ],
                  my_order: 3,
                  webinar: 3
                },
            ],        
        }
    }
}
</script>

<style lang="scss">
.no-border-btn{
    border-bottom:0!important;
}

</style>