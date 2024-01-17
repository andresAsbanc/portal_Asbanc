// import Cookies from 'universal-cookies';
import jsonData from './countries.json'
export const state = () => ({
    tokenAuth:'',    
    username:'',
    pass:'',
    isOpenSearch:false,
    FootHead:'',
    SeoG:[],
    cookieMsg:'',
    countries: jsonData,
    monthNames:{
      "01":'Enero',
      "02":'Febrero',
      "03":'Marzo',
      "04":'Abril',
      "05":'Mayo',
      "06":'Junio',
      "07":'Julio',
      "08":'Agosto',
      "09":'Septiembre',
      "10":'Octubre',
      "11":'Noviembre',
      "12":'Diciembre',
      "Mes":'Mes'
    }
  })
  
  export const mutations = {
    savingToken(state,text){
      state.tokenAuth = text;
    },
    openSearchBox(state,text){
        state.isOpenSearch = text;
    },      
    UsernameEmpresa(state,text){
      state.username = text;
    },
    PassEmpresa(state,text){
      state.pass = text;
    },
    FooterHeader(state,FootHead){
      state.FootHead = FootHead
    },
    SeoGeneral(state,seo){
      state.SeoG = seo
    },
    CookieMessage(state,cookie){
      state.cookieMsg = cookie
    }
  }
  
  export const actions = {
    async getFooterHeaderData ({ commit }) {
      const data = await this.$axios.$get(`/header-footer/`)
      commit('FooterHeader', data[0])
    },
    async getGeneralSeo ({ commit }) {
      const data = await this.$axios.$get(`/seo/`)
      commit('SeoGeneral', data)
    },
    async getCookieText ({ commit }) {
      const cook = await this.$axios.$get(`/other-pages/`)
      if(cook.length){
        var cookie = cook[0].cookie_message
      }
      commit('CookieMessage', cookie)
    }
  }
  // getters
  export const getters = {
    getAllCountries: (state) =>{
      // return state.json
      return state.countries
    }
  }