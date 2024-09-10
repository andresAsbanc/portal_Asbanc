<template>
  <div class="bg-white-border glosary-border">
      <div class="container pb-4 mt-0">
        <h1 class="title">Glosario</h1>
        <div class="search">
         <input type="text" @change="searching(searchGlossary)" placeholder="Escribe para empezar..." v-model="searchGlossary" class="search-input">
         <b-form-select @change="selectedCategoria(selectedCategory)" class="select-categories" v-model="selectedCategory" >
             <template #first>
                <b-form-select-option :value="null" disabled>Categoria</b-form-select-option>
            </template>
            
            <b-form-select-option v-for="(category,index) in Categories" :key="index" :value="category">{{category}}</b-form-select-option>
         </b-form-select>
        </div>
        <div>
            <client-only>
                <b-card class="glosario" no-body>
                <b-tabs pills card :class="searchi ? 'if-search':''" >
                <b-tab @click="selectedLetter(letter.char)" v-for="(letter,index) in letters" :key="index"  :title="letter.char">
                    <b-card-text>
                        <div class="accordion voceros glosary" role="tablist" v-if="!loading">
                            <b-card no-body  v-for="(glossary,idx) in glossaries" :key="glossary.id" :active="idx == 0">
                                <b-card-header header-tag="header" role="tab">
                                    <b-button :class="`accordion-btn d-flex justify-content-between event-${idx}`"  block v-b-toggle="`event-${idx}`">
                                        <span class="pl-sm-5 pl-3"><b>{{ glossary.term }}</b></span>                                  
                                        <span>
                                            <img src="/images/chevron-blue.png" alt="">
                                        </span>
                                    </b-button>
                                </b-card-header>
                                <b-collapse :id="`event-${idx}`"  accordion="my-accordion" role="tabpanel">
                                    <b-card-body class="pl-sm-5 pr-sm-5 ml-sm-3 mr-sm-2">                             
                                        <p class="t-blue font-weight-bold  pl-4 pr-4 pt-3 pl-sm-0 pr-sm-0 " v-html="glossary.meaning"></p>
                                    </b-card-body>
                                </b-collapse>
                            </b-card>                           
                        </div>
                        <div v-else>
                            <b-skeleton height="70px" type="input"></b-skeleton>
                            <b-skeleton height="70px" type="input" class="mt-2"></b-skeleton>
                        </div>
                    </b-card-text>
                    <h4 v-if="isEmpty" class="t-blue font-weight-bold text-center"> No hay información..</h4>
                </b-tab>                
                </b-tabs>
            </b-card>
            </client-only>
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
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'GLOSSARY')
        const glossaries = await $axios.$get(`/glossary/`)             
        const letters = await $axios.$get(`/glossary/start-with/`) 
        const otherPages = await $axios.$get(`/other-pages/`)
        return { glossaries,otherPages,letters, seo }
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
            searchGlossary:'',
            glossaries:[],            
            selectedCategory: null,
            filterLetter:null,
            loading:false,
            isEmpty:false,
            searchi:false,
            options: [
                { value: null, text: 'Categoría' },
                { value: 'a', text: 'test' },
                { value: 'b', text: 'prueba'},            
            ]
        }
    },
    methods:{
        async selectedLetter(letter){
            this.searchGlossary = ''
            this.filterLetter = letter               
            this.loading = true      
            this.isEmpty = false 
            this.searchi = false
            if(letter){
                if(this.selectedCategory){
                    var selected = await this.$axios.$get(`/glossary/?category=${this.selectedCategory}&start_with=${letter}`)
                }else{
                    var selected = await this.$axios.$get(`/glossary/?start_with=${letter}`)
                }           
                this.loading = false
                this.glossaries = selected
                this.isEmpty = (this.glossaries.length == 0) ? true : false
            }
        },
        async selectedCategoria(category){   
            this.searchGlossary = ''  
            this.loading = true      
            this.isEmpty = false 
            if(category){
                var selected = await this.$axios.$get(`/glossary/?start_with=${this.filterLetter}&category=${category}`)
                this.loading = false                                                                                                    
                this.glossaries = selected                
                this.isEmpty = (this.glossaries.length == 0) ? true : false
            }
        },
        async searching(text){     
            this.loading = true      
            this.isEmpty = false            
            this.searchi = true
            if(text){
                var selected = await this.$axios.$get(`/glossary/?term=${text}`)
                this.loading = false                                                                                                    
                this.glossaries = selected                
                this.isEmpty = (this.glossaries.length == 0) ? true : false
            }
        }
    },
     computed:{
        Categories(){
            var categories = this.otherPages[0].tagging_first.split('|')
            return categories;
        }
    },
    mounted(){      
        this.selectedLetter(this.letters[0].char)  
    }
}

</script>

<style lang="scss">
    .glosario{
        background-color: transparent;
        border:0;
        .tabs{
            border:0;
            .card-header{
                background-color: transparent;
                border:0;
                .nav{
                    border-bottom:inherit;
                    max-width:100%;
                    display:flex;
                    justify-content: flex-start;
                    @media screen and (min-width:1022px)  and (max-width:1025px)  and (orientation:landscape) {
                        justify-content: flex-start;    
                    }
                    .nav-item{
                        .nav-link{
                            color:white;
                            background-color:#DADADA;
                            border-radius: 15px 0px;
                            margin-right:3px;
                            text-transform: uppercase;
                            font-weight: 600;
                            width: 40px;
                            height: 38px;
                            padding: 0 10px;
                            font-size: 1rem;
                            display: flex;
                            justify-content: center;
                            align-content: center;
                            align-items: center;
                            @media screen and (min-width:1025px){
                                width:36px;
                                height:36px;
                            }
                          
                            @media screen and (min-width:390px) and (max-width:415px) and (orientation:portrait){
                                margin-right:4px;
                            }
                            @media screen and (min-width:370px) and (max-width:376px) and (orientation:portrait){
                                margin-right: -1px;
                            }
                            @media screen and (max-width:370px){
                                margin-right: -1px;    
                                width: 38px;
                                height: 35px;
                            }
                            &:after,&:before{
                                background-color: transparent;
                                border-bottom:inherit;
                            }                            
                            &.active{
                                color:#001D85;
                                background-color:#5ec5e5;
                            }
                        }
                        @media screen and (min-width:1000px) and (max-width:1024px) and (orientation:landscape){                                
                            margin:4px 1px 2px 3px;
                        }
                        @media screen and (min-width:501px) and (max-width:900px) and (orientation:landscape){                                
                            margin:4px 1px 2px 3px;                            
                        }
                        @media screen and (max-width:768px) and (orientation: portrait) { 
                            margin:4px 1px 2px 3px;                                                            
                        }
                        
                    }
                    @media screen and (min-width:501px) and (max-width:900px) and (orientation:landscape){                                
                        justify-content: start;                            
                    }
                    @media screen and (max-width:768px) and (orientation: portrait) {                                
                        justify-content: flex-start;                                                            
                    }
                }
            }
        }
        @media screen and (min-width:301px) and (max-width:900px){                                
            margin-top:-25px;
        }
    }
    .search{
        display: flex;
        flex-direction: row;
        padding-left:20px;
        margin-bottom:30px;    
        @media screen and (min-width:501px) and (max-width:900px) and (orientation:landscape){                                
            flex-direction: column;
        }
        @media screen and (max-width:600px) {                                
            flex-direction: column;                                
        }    
        .search-input{
            background-color: transparent;
            border:0;
            border-bottom: 1px solid #001D85;
            width:100%;
            color:#001D85;
            background-image:url('/images/search.png');
            background-size:30px;
            background-position-x: 0%;
            background-position-y: 50%;
            background-repeat: no-repeat;
            padding-left:40px;
            -webkit-appearance: none;
            border-radius: 0;
            -webkit-border-radius:0;
            @media screen and (min-width:501px) and (max-width:900px) and (orientation:landscape){                                
                width:95%;
                background-image: inherit;
                padding-left:0px;
                padding-bottom:10px;
            }
            @media screen and (max-width:600px) {    
                width:95%;
                background-image: inherit;
                padding-left:0px;
                padding-bottom:10px;
            }
            &:focus,&:active{                
                outline: inherit;
            }
            &::placeholder{
                color:#DADADA;
            }
        }
        .select-categories{
            width:250px;
            border:0;
            color:#001D85;
            font-weight: 600;
            font-family: "Barlow";
            font-size: 1.2rem;
            -webkit-appearance: none;
            background-image:url('/images/chevron-blue.png');
            background-size:15px;
            background-position-x: 80%;
            background-repeat: no-repeat;
            text-align: center;
            padding-left:35px;      
            @media screen and (min-width:1022px) and (max-width:1025px) and (orientation:landscape){  
                width:270px;
            }
            @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){  
                width:300px;
                padding-left:20px;
            }
            @media screen and (min-width:501px) and (max-width:900px) and (orientation:landscape){                                
                margin:auto;
                margin-top:10px;
            }
            @media screen and (max-width:600px) {                                
                margin:auto;
                margin-top:10px;          
                width: fit-content; 
                width:-webkit-fit-content;                     
                padding-right:60px;
            }       
            &::-ms-expand{
                display: none;
            }
        }
    }
    .if-search{
        .nav-link{
            &.active{
                    color: white!important;
                    background-color: #DADADA!important;
            }
        }
    }

</style>