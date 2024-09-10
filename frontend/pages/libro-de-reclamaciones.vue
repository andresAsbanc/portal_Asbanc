<template>
  <div class="bg-white-border">
        <client-only>
            <div class="container reclamacion">
            <div class="title pl-5 pr-5 pl-sm-1 pr-sm-1 pt-1 pt-3">Libro de reclamaciones</div>
            <ValidationObserver ref="bookClaim">
            <section> <!-- personal data -->
                <h3>1. Datos personales</h3>
                <div class="form-content">
                        <div class="col-12 row justify-content-center justify-content-sm-start">
                            <p class="t-blue mr-sm-5 font-weight-bold label-radio" :class="youngSelected ? 't-pink':''">¿Eres menor de edad? *</p>                        
                            <b-form-group  v-slot="{ ariaDescribedby }">    
                                <ValidationProvider name="¿eres menor de edad?" rules="excluded:null|required" v-slot="{  }">                                                
                                <b-form-radio-group
                                    id="radio-group-1"
                                    v-model="selectedAge"
                                    @change="ifYoung"
                                    :options="optionsAge"
                                    :aria-describedby="ariaDescribedby"
                                    name="radio-options"
                                    class="pl-4 pl-sm-1"                                    
                                ></b-form-radio-group>     
                                <!-- <span class="msg-error checkbox-error mt-1">{{ errors[0] }}</span> -->
                                </ValidationProvider>                      
                            </b-form-group>
                        </div>
                        <div class="col-12">
                            <b-row class="my-1">
                                <b-col xs="12" sm="6" class="pl-sm-0 pr-sm-0">
                                    <ValidationProvider name="Tipo de documento"  rules="required|alpha_spaces|min:2" v-slot="{ invalid,errors,dirty }">                      
                                    <b-form-select @keypress="onlyLetters" v-model="selectedDoc" @change="selectingDoc(selectedDoc)" :class="invalid && dirty || errors[0] ? 'invalid-input':''" :options="optionsDoc"></b-form-select>                                    
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" class="pt-3 pt-sm-0 pr-sm-0" sm="6">
                                    <ValidationProvider name="nro. documento" :rules="`required|alpha_num|min:8|max:${maxLengthDocSelected}`" v-slot="{ invalid,errors,dirty }">                      
                                        <b-form-input @keypress="onlyNumberOrAlphaNumeric($event,selectedDoc)" :disabled="selectedDoc == null"  :maxlength="maxLengthDocSelected" :class="invalid && dirty || errors[0] ? 'invalid-input':''" v-model="document_number" placeholder="Número de documento *" type="tel"></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                                </b-col>
                            </b-row>
                        </div>  
                        <div class="col-12">
                            <b-row class="my-3">                            
                                <b-col xs="12" sm="4" class="pl-sm-0 ">
                                    <ValidationProvider name="Nombres"  rules="required|alpha_spaces|min:2" v-slot="{ invalid,errors,dirty }">                      
                                        <b-form-input @keypress="onlyLetters" v-model="names" :class="invalid && dirty || errors[0] ? 'invalid-input':''" placeholder="Nombres *" type="text"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="4" class="pt-3 pt-sm-0 pl-sm-0">
                                    <ValidationProvider name="P. apellido"  :rules="{required:first_last_name_required,alpha_spaces:true,min:2}" v-slot="{ invalid,errors,dirty }">                      
                                        <b-form-input @keypress="onlyLetters" ref="touch" v-model="first_last_name" :class="invalid && dirty || errors[0] ? 'invalid-input':''" placeholder="Primer apellido *" type="text"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="4" class="pt-3 pt-sm-0 pl-sm-0 pr-sm-0">
                                    <ValidationProvider name="S. apellido"  rules="alpha_spaces|min:2" v-slot="{ invalid,errors,dirty }">                      
                                        <b-form-input @keypress="onlyLetters" v-model="second_last_name" :class="invalid && dirty || errors[0] ? 'invalid-input':''" placeholder="Segundo apellido" type="text"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                            </b-row>
                        </div> 
                        <div class="col-12" v-show="selectedAge">
                            <p class="pt-3 t-blue font-weight-bold">Datos del Apoderado</p>
                            <b-row class="my-1">
                                <b-col xs="12" sm="6" class="pl-sm-0 pr-sm-0">
                                    <ValidationProvider name="Aporedado" :rules="{excluded:null,required:youryoung}" v-slot="{ invalid,errors }">                                                
                                        <b-form-select v-model="selectedDoc_agent" :class="invalid || errors[0] ? 'invalid-input':''" @change="selectingDocRepresent(selectedDoc_agent)" :options="optionsDoc"></b-form-select>
                                    <!-- <span class="msg-error checkbox-error">{{ errors[0] }}</span> -->
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="6" class="pt-3 pt-sm-0">
                                    <ValidationProvider name="número de documento"  :rules="{required:youryoung,alpha_num:true,min:8,max:maxLengthDocRepresentSelected}" v-slot="{ invalid,errors }">                      
                                        <b-form-input :maxlength="maxLengthDocRepresentSelected" :disabled="selectedDoc_agent == null" @keypress="onlyNumberOrAlphaNumeric($event,selectedDoc_agent)" :class="invalid || errors[0] ? 'invalid-input':''" v-model="document_number_agent" placeholder="Número de documento" type="tel"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                            </b-row>
                        </div>  
                        <div class="col-12" v-show="selectedAge">
                            <b-row class="my-3">                            
                                <b-col xs="12" sm="4" class="pl-sm-0 ">
                                    <ValidationProvider name="nombres"  :rules="{alpha_spaces:true,required:youryoung, min:2}" v-slot="{ invalid,errors}">      
                                        <b-form-input v-model="names_agent" :class="invalid || errors[0] ? 'invalid-input':''" placeholder="Nombres *" type="text"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="4" class="pt-3 pt-sm-0 pl-sm-0 ">
                                    <ValidationProvider name="P. apellido"  :rules="{alpha_spaces:true,required:youryoung, min:2}" v-slot="{ invalid,errors}">      
                                    <b-form-input @keypress="onlyLetters" :class="invalid || errors[0] ? 'invalid-input':''" v-model="first_last_name_agent"  placeholder="Primer apellido *" type="text"></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="4" class="pt-3 pt-sm-0 pl-sm-0 pr-sm-0">
                                    <ValidationProvider name="S. apellido"  :rules="{alpha_spaces:true, min:2}" v-slot="{ invalid,errors}">      
                                    <b-form-input @keypress="onlyLetters" :class="invalid || errors[0] ? 'invalid-input':''" v-model="second_last_name_agent" placeholder="Segundo apellido" type="text"></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                            </b-row>
                        </div>
                        <div class="col-12 row justify-content-center justify-content-sm-start">
                            <p class="t-blue mr-sm-5 font-weight-bold label-radio" :class="ifNotBusinessSelected ? 't-pink':''">¿Representa a una empresa? *</p>
                            <b-form-group  v-slot="{ ariaDescribed }">                        
                                <b-form-radio-group
                                    id="radio-group-2"
                                    @change="ifRepresent"
                                    v-model="is_a_business"
                                    :options="optionsRepresent"
                                    :aria-describedby="ariaDescribed"
                                    name="radio-options2"
                                    class="pl-4 pl-sm-1"
                                ></b-form-radio-group>
                            </b-form-group>                       
                        </div>
                        <div class="col-12">
                            <b-row v-if="is_a_business" class="my-3">                            
                                <b-col xs="12" sm="4" class="pl-sm-0">
                                    <ValidationProvider name="RUC" :rules="{numeric:true,required:if_business, min:11,max:11}" v-slot="{ invalid,errors }"> 
                                    <b-form-input :class="invalid || errors[0] ? 'invalid-input':''" @keypress="onlyNumber" v-model="ruc_business" maxlength="11" :required="if_business" placeholder="RUC *" type="tel"></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="8" class="pt-3 pt-sm-0 pl-sm-0 pr-sm-0">
                                    <ValidationProvider name="razón social" :rules="{alpha_spaces:true,required:if_business, min:2}" v-slot="{ invalid,errors }"> 
                                        <b-form-input  :class="invalid || errors[0] ? 'invalid-input':''" v-model="business_name" :required="if_business" placeholder="Razón social *" type="text"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>                            
                            </b-row>
                        </div>
                </div>
            </section>
            <section> <!-- contact data -->
                <h3>2. Datos del contacto</h3>
                <div class="form-content">                   
                        <div class="col-12">
                            <b-row class="my-1">                            
                                <b-col xs="12" sm="3" class="pl-sm-0">
                                    <ValidationProvider name="email"  rules="required|email" v-slot="{ invalid,errors,dirty }">      
                                        <b-form-input placeholder="E-mail *"  :class="invalid && dirty || errors[0] ? 'invalid-input':''" v-model="email" type="email" required></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="3" class="pt-3 pt-sm-0 pl-sm-0">
                                    <ValidationProvider name="Teléfono"  rules="numeric|min:7|max:9" v-slot="{ invalid,errors,dirty }">      
                                    <b-form-input @keypress="onlyNumber" :class="invalid && dirty || errors[0] ? 'invalid-input':''" placeholder="Teléfono fijo" maxlength="9" v-model="telephone" type="tel"></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="3" class="pt-3 pt-sm-0 pl-sm-0">
                                    <ValidationProvider name="celular"  :rules="{ required:true,numeric: true, min: 9,max: 9, regex: /^([9]{1})([0-9]{1})/ }" v-slot="{ invalid,errors,dirty }">      
                                    <b-form-input @keypress="onlyNumber" :class="invalid && dirty || errors[0] ? 'invalid-input':''" placeholder="Celular *" maxlength="9" v-model="mobile" type="tel"></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="3" class="pt-3 pt-sm-0 pl-sm-0 pr-sm-0">                                                                            
                                    <ValidationProvider name="operador"  :rules="{ required:true, excluded:null }" v-slot="{ invalid,errors,dirty }">      
                                        <b-form-select  v-model="mobile_operator" :options="optionOperator"  :class="invalid && dirty || errors[0] ? 'invalid-input':''" required></b-form-select>                                                                        
                                        <span class="msg-error combo-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>                            
                            </b-row>
                        </div>  
                        <div class="col-12">
                            <b-row class="my-3 litte-space-msg">                            
                                <b-col xs="12" sm="6" class="pl-sm-0">
                                    <ValidationProvider name="Direccion actual"  :rules="{min:2,required: isRequired}" v-slot="{ invalid,errors,dirty }">      
                                        <b-form-input v-model="current_address" :class="invalid && dirty || errors[0] ? 'invalid-input':''" :required="whereSendMail == 'direction-card'" placeholder="Dirección actual"  type="text"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>
                                <b-col xs="12" sm="6" class="pt-3 pt-sm-0 pr-sm-0 pl-sm-0">
                                    <ValidationProvider name="referencia"  :rules="{min:2,required: isRequired}" v-slot="{ invalid,errors,dirty }">      
                                        <b-form-input v-model="reference" :class="invalid && dirty || errors[0] ? 'invalid-input':''" :required="whereSendMail == 'direction-card'" placeholder="Referencia" type="text"></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-col>                           
                            </b-row>
                        </div> 
                        <div class="col-12 row pt-3 justify-content-center justify-content-sm-start">
                            <p class="t-blue mr-sm-5 font-weight-bold label-radio text-center text-sm-left" :class="ifSelectedCard ? 't-pink':''">¿Dónde le enviamos la carta de respuesta? *</p>
                            <b-form-group class="pr-5 pr-sm-0 column-radios">                        
                                <b-form-radio-group
                                @change="whereSend"
                                    id="radio-group-3"
                                    v-model="whereSendMail"
                                    :options="optionsSendMail"                                
                                    name="radio-options3"
                                ></b-form-radio-group>
                            </b-form-group>
                        </div>
                </div>
            </section>
            <section> <!-- contact data -->
                <h3>3. Detalles del reclamo</h3>
                <div class="form-content">                   
                        <div class="col-12 row pl-sm-4">
                            <b-col xs="12" sm="6" class="pb-4 pb-sm-0 pl-sm-0 pr-sm-0">                                  
                                <div class="service-dropdown" :class="serviceSelected ? 'invalid-dropdown':''">
                                    <b-button v-b-toggle.temas-1 variant="link">{{textServices}} <img src="/images/chevron-blue.png" alt=""></b-button>
                                    <b-collapse id="temas-1" class="mt-2 dropdown-radius" v-if="otherPages[0].reclamations[0].services.length">
                                        <b-card v-for="service in otherPages[0].reclamations[0].services" :key="service.id">                            
                                            <!-- <b-button v-b-toggle="`collapse-${service.id}-inner`" size="sm">{{ service.name }} {{service.groups.length}}</b-button> -->
                                             <template v-if="service.groups.length > 0">
                                                <b-button v-b-toggle="`collapse-${service.id}-inner`" size="sm">{{ service.name }}</b-button>
                                            </template>
                                            <template v-else>
                                                <b-button @click.prevent="selectTheme(service.name)" size="sm" class="no-subtheme">{{ service.name }}</b-button>
                                            </template>
                                            <b-collapse :id="`collapse-${service.id}-inner`" class="mt-2">
                                                <b-card class="subservice" @click.prevent="selectSub(sub.id,sub.name)" v-for="sub in service.groups" :key="sub.id">{{ sub.name }}</b-card>
                                            </b-collapse>
                                        </b-card>                         
                                    </b-collapse>                                        
                                </div>
                            </b-col>
                                <b-col xs="12" sm="6" class="pl-sm-4 pr-sm-0">
                                    <b-form-group  v-slot="{ ariaDes }">                        
                                        <b-form-radio-group
                                            id="radio-reclaim"
                                            v-model="selectedreClaim"
                                            :options="optionsreClaim"                                            
                                            :aria-describedby="ariaDes"
                                            name="radio-optionsAge"
                                            :class="ifSelectedreclaim ? 'invalid-checkbox':''"
                                        ></b-form-radio-group>
                                    </b-form-group>
                                </b-col>
                        </div>             
                        <div class="col-12 row pt-3 pl-sm-1 pr-sm-1">
                        <h4 class="t-blue font-weight-bold pl-4 pl-sm-4 ml-sm-2 centering-text">Descripción</h4>
                        <p class="t-blue font-weight-bold pl-4 pl-sm-4 ml-sm-2" v-html="otherPages[0].reclamations[0].description"></p>
                        <h4 class="t-blue font-weight-bold pb-4 pt-4 pl-4 pl-sm-4 ml-sm-2 centering-text">Detalle *</h4>
                        <ValidationProvider class="w-100" name="mensaje"  :rules="{min:5,required: true}" v-slot="{ invalid,errors,dirty }">      
                            <textarea v-model="detail" name="mensaje-detalle" id="mensaje-detalle" maxlength="500" :class="invalid && dirty || errors[0] ? 'invalid-input':''" class="form-control barlow ml-3 ml-sm-4" placeholder="Escriba su mensaje aquí" cols="30" rows="6"></textarea>
                            <span class="msg-error pl-4 pt-1">{{ errors[0] }}</span>
                        </ValidationProvider>
                        <h4 class="t-blue font-weight-bold mt-4 pt-3 pl-4 pl-sm-4 centering-text">Documentos adjuntos</h4>
                        <b-row class="my-3">                            
                                <b-col xs="12" md="8" class="pr-sm-4">                                
                                    <p class="t-blue font-weight-bold pr-sm-5 pl-4 pl-sm-4">Puede adjuntar vouchers, estados de cuenta, imágenes, u otros documentos para sustentar su reclamo</p>
                                </b-col>
                                <b-col xs="12" md="4" class="pl-sm-4 pr-0 pr-sm-4 pl-4 pl-sm-4">                                
                                    <div>
                                        <p class="alert-file-upload t-pink" v-if="files">{{fileValidateText}}</p>                                        
                                            <input type="file" id="upload" ref="files" multiple @change="handleFileUpload()" hidden/>                                            
                                        <label class="label_file_btn btn btn-global btn-blue" for="upload">Subir archivo</label>
                                    </div>
                                    <br>
                                    <small class="t-pink small-text pl-4 pr-4 pl-sm-3 pl-lg-0 pr-sm-0 d-block">*Los formatos permitidos son: PNG, JPEG, GIF, DOCX, DOC, XLS, XLSX, PDF.</small>
                                </b-col>                           
                            </b-row>
                            <p class="t-blue font-weight-bold pl-4 pl-sm-4" v-html="otherPages[0].reclamations[0].indications"></p>                        
                        </div>
                        <div class="d-flex justify-content-center mx-auto mt-4 mb-4">
                            <recaptcha class="d-block"
                                @error="onError"
                                @success="onSuccess"
                                @expired="onExpired"
                            />                        
                        </div>
                        <p class="t-blue font-weight-bold pr-sm-5 pl-3 pr-4 pr-sm-1 pl-sm-1 text-left" >El CAPTCHA es un sistema de seguridad que nos permite asegurar que es Usted quien está realizando la presente operación.</p>
                </div>
                    
            </section>
            </ValidationObserver>            
            <div class="mx-auto d-flex justify-content-center ml-5 mr-5 mt-5 mb-2">                   
                <button @click.prevent="contactSend()" class="btn btn-global btn-blue" >{{sendtext}}</button>              
            </div>
            <span class="alert-msj mx-auto d-block mb-4">{{messageNotification}}</span>
            <p class="t-blue font-weight-bold pl-sm-5 pr-sm-5 pl-2 pr-2 pl-sm-1 text-center" v-html="otherPages[0].reclamations[0].footer_page"></p>
        </div>
        <div class="modal-info">                    
                <b-modal modal-class="modal-thanks" hide-header ref="thanks-modal" data-backdrop="static" data-keyboard="false" centered hide-footer>
                <div class="d-block text-center">
                    <img src="/images/the_book.png" alt="">
                    <h3 class="pb-3">                
                        <span>{{ nameClaimer }},</span><br>
                        Hemos recibido su caso.
                        Su código es el:
                    </h3>
                    <div class="the_code mb-4">
                        <span>{{your_code}}</span>
                    </div>
                </div>
                <b-button class="mt-3 bottom-btn-close" block @click="hideModal">Cerrar</b-button>        
                </b-modal>
        </div>
      </client-only>
      <div class="overlay-book" v-if="loading">
          <div class="spin">
                <b-spinner variant="primary" type="grow" label="Spinning"></b-spinner>
          </div>
      </div>
	  <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>
</template>

<script>
import { ValidationObserver, ValidationProvider } from "vee-validate";
import Whatsapp from '~/components/Globals/whatsapp.vue'
export default {
    components:{
        ValidationObserver,
        ValidationProvider,
		Whatsapp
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
        const seo  = seos.filter((seo) => seo.origin == 'COMPLAINTBOOK')                     
        const otherPages = await $axios.$get(`/other-pages/`)   
        return { otherPages,seo }
    },    
    watch:{
        'selectedreClaim'(val){
            if(val != null){
                this.ifSelectedreclaim = false
            }
        },
        'selectedAge'(val){
            if(val == false){
                this.names_agent = ''
                this.first_last_name_agent = ''
                this.second_last_name_agent = ''
                this.selectedDoc_agent = null
                this.document_number_agent = ''                
            }
            if(val != null){
                this.youngSelected = false
            }
        },
        'is_a_business'(val){
            if(val == false){
                this.ruc_business = ''
                this.business_name = ''
            }
            if(val != null){
                this.ifNotBusinessSelected = false
            }
        }
    },
    methods:{      
        cleanInputs(){
           this.document_number = ''
            this.names = ''
            this.first_last_name = ''
            this.second_last_name = ''
            this.selectedDoc_agent = ''
            this.document_number_agent = ''
            this.names_agent = ''
            this.first_last_name_agent = ''
            this.second_last_name_agent = ''
            this.serviceSelected = false,
            this.is_a_business = ''
            this.if_business = false
            this.ruc_business = ''
            this.business_name = ''
            this.email = ''
            this.telephone = ''
            this.mobile = ''
            this.mobile_operator = null            
            this.current_address = ''
            this.reference = ''
            this.send_to_email = ''
            this.send_to_card = ''
            this.selectedClaim = ''
            this.is_claim = ''
            this.is_complaint = ''
            this.detail = ''
            this.selectedAge = null                        
            this.youryoung = false
            this.isyoung = false
            this.selectedreClaim = null
            this.is_a_business = null
            this.selectedDoc = null
            this.selectedDoc_agent = null
            this.whereSendMail = null
            this.selectedClaim = null
            this.textServices = 'Servicio *'
        },        
        selectingDoc(doc){
            this.document_number = ''
            if(doc == 'PASSPORT' || doc == 'CE'){
                this.maxLengthDocSelected = 12;
            }else{
                this.maxLengthDocSelected = 8;
            }
        },
        msgErrorAll(isNull,field){
            if(isNull){
                return `El campo ${field} es obligatorio`
            }else{
                return ''
            }
        },
        selectingDocRepresent(doc){
            this.document_number_agent = ''
            if(doc == 'PASSPORT' || doc == 'CE'){
                this.maxLengthDocRepresentSelected = 12;
            }else{
                this.maxLengthDocRepresentSelected = 8;                
            }
        },
        selectTheme(name){
            this.textServices = name
            this.selectedClaim = name
            this.$root.$emit('bv::toggle::collapse', 'temas-1')
        },
        hideModal() {
            this.$refs['thanks-modal'].hide()
        },
        showModal() {
            this.$refs['thanks-modal'].show()
        },
        onlyNumberOrAlphaNumeric($event,typeDoc){
            var re = /[A-Za-z0-9_]/.test($event.key);
            var reNumber = /[0-9_]/.test($event.key);
            if(typeDoc == 'PASSPORT' || typeDoc == 'CE'){
                if (!re) {
                    $event.preventDefault();
                    return false;
                }
            }else{
                if (!reNumber) {
                    $event.preventDefault();
                    return false;
                }
            }
           
        },
        onlyNumber ($event) {            
            let keyCode = ($event.keyCode ? $event.keyCode : $event.which);
            if ((keyCode < 48 || keyCode > 57) && keyCode !== 46) { 
                $event.preventDefault();
            }
        },
        onlyLetters ($event) {            
            let keyCode = ($event.keyCode ? $event.keyCode : $event.which);              
            if (!(keyCode > 64 && keyCode < 91 || keyCode > 96 && keyCode < 123 || keyCode === 32 || keyCode === 241 || keyCode > 202 && keyCode < 251)) {                 
                $event.preventDefault();
            }
        },
        onlyNumericPlus ($event) {                        
            if (!($event.key >= 48 && $event.key <= 57) || ($event.key >= 96 && $event.key <= 109)) { 
                $event.preventDefault();
            }            
        
        },
        selectSub(id,name){            
            this.textServices = name
            this.selectedClaim = name
            this.$root.$emit('bv::toggle::collapse', 'temas-1')
        },
        ifYoung(){            
            if(this.selectedAge){
                this.youryoung = true
            }else{
                this.youryoung = false
            }
        },
        ifRepresent(){
            if(this.is_a_business){
                this.if_business = true
            }else{
                this.if_business = false
            }
        },
        whereSend(){            
            if(this.whereSendMail == 'email'){
                this.isRequired = false
                this.send_to_email = true
                this.send_to_card = false
            }else if(this.whereSendMail == 'direction-card'){
                this.isRequired = true
                this.send_to_email = false
                this.send_to_card = true
            }
            this.ifSelectedCard = false
        },        
        typeComplaint(){            
            if(this.selectedreClaim == 'claim'){
                this.is_claim = true
                this.is_complaint = false
            }else if(this.selectedreClaim == 'complaint'){
                this.is_claim = false
                this.is_complaint = true
            }
        },
        async contactSend(){
            var vm = this;   
            var valid = await this.$refs.bookClaim.validate();
            const token = await this.$recaptcha.getResponse()     
            this.nameClaimer = this.names      
            this.typeComplaint()          
            await this.$recaptcha.reset()         
                var data = {
                'is_adult':vm.selectedAge,
                'document_type':vm.selectedDoc,
                'document_number':this.document_number,
                'name':this.names,
                'first_last_name':this.first_last_name,
                'second_last_name':this.second_last_name,
                'representative_document_type':this.selectedDoc_agent,
                'representative_document_number':this.document_number_agent,
                'representative_name':this.names_agent,            
                'representative_first_last_name':this.first_last_name_agent,
                'representative_second_last_name':this.second_last_name_agent,
                'is_a_business':this.is_a_business,
                'ruc':this.ruc_business,            
                'business_name':this.business_name,
                'email':this.email,
                'phone':this.telephone,
                'mobile':this.mobile,
                'mobile_type':this.mobile_operator,
                'address':this.current_address,
                'reference':this.reference,
                'send_to_email':this.send_to_email,
                'send_to_card':this.send_to_card,
                'service':this.selectedClaim,
                'is_claim':this.is_claim,
                'is_complaint':this.is_complaint,            
                'detail':this.detail                
                }   
            if(vm.selectedreClaim == null){                
                vm.ifSelectedreclaim = true
            }else{
                vm.ifSelectedreclaim = false
            }         
            if(this.first_last_name == ''){                
                this.$refs.touch.focus()
            }
            if(this.textServices == 'Servicio *'){                
                this.serviceSelected = true
            }else{
                this.serviceSelected = false
            }
            if(this.is_a_business == null){
                this.ifNotBusinessSelected = true
            }else{
                this.ifNotBusinessSelected = false
            }
            if(this.whereSendMail == null){
                this.ifSelectedCard = true
            }else{
                this.ifSelectedCard = false
            }
            if(vm.selectedAge == null){
                   vm.isyoung = true
                   this.youngSelected = true
               }else{
                   vm.isyoung = false
                   this.youngSelected = false
               }
             
           if(valid){                           
               if(vm.canSendit && vm.AllInputsRight && vm.isAdult && vm.isBusiness && vm.fileValidate && vm.selectedreClaim != null){               
               vm.messageNotification = '' 
                vm.first_last_name_required = false;                  
               if(vm.isRequired){       
                   vm.loading = true               
                   if(vm.reference.length > 2 && vm.current_address.length > 2){
                        vm.$axios.$post('complain-book/',data).then(function(response){   
                                              
                            if(response.status_code == 200){                           
                                vm.your_code = response.complaint_book; 
                                vm.$refs.bookClaim.reset();      
                                vm.cleanInputs()
                                // console.log(vm.$refs.files.files.length)                               
                                let formData = new FormData();
                                for( var i = 0; i < vm.$refs.files.files.length; i++ ){
                                let file = vm.$refs.files.files[i];
                                    formData.append('files[' + i + ']', file);
                                    vm.$axios.$post(`complain-book/file/${file.name}/${response.uuid}/`,file, {headers: {'Content-Type': 'multipart/form-data'}}).then(function(response){                                                                              
                                    })    
                                }  
                                vm.showModal()     
                                vm.loading = false                                                                                                                                                                                                                                        
                            }else{
                                console.log('Algo ha sucedido..' + response.status_code);
                                vm.loading = false
                            }           
                        });  
                   }else{
                       vm.messageNotification = 'Debes completar los campos Dirección actual y referencia'
                   }
               }else{                   
                   vm.loading = true                        
                    vm.$axios.$post('complain-book/',data).then(function(response){
                        if(response.status_code == 200){                           
                            vm.your_code = response.complaint_book;   
                            vm.$refs.bookClaim.reset();   
                            vm.cleanInputs()                            
                            let formData = new FormData();
                            for( var i = 0; i < vm.$refs.files.files.length; i++ ){
                            let file = vm.$refs.files.files[i];
                                formData.append('files[' + i + ']', file);
                                vm.$axios.$post(`complain-book/file/${file.name}/${response.uuid}/`,file, {headers: {'Content-Type': 'multipart/form-data'}}).then(function(response){                                                                       
                                })    
                            }  

                            vm.showModal() 
                            vm.loading = false                                                                                                                             
                        }else{
                            console.log('Algo ha sucedido..' + response.status_code);
                            vm.loading = false
                        }           
                    });  
               }
                
           }else{
               vm.messageNotification = 'Debes completar los campos obligatorios (*)'
           }
           }else{
               vm.messageNotification = 'Debes completar los campos obligatorios (*)'              
           }
        },
        onSuccess (token) {
            // console.log('Succeeded:', token)
            this.canSendit = true
        },
        onExpired () {
            console.log('Expired token')
            this.canSendit = false
        },
        onError (error) {
            // console.log('Error:', error)
            this.canSendit = false
        },
          handleFileUpload() {
            let formData = new FormData(); // creates a new FormData object            
            for( var i = 0; i < this.files.length; i++ ){
            let file = this.files[i];
                formData.append('files[' + i + ']', file);
            }        
            let type = this.$refs.files.files[0].type;
            if(type.includes('image') || type.includes('application')){
                this.fileValidate = true
                this.fileValidateText = 'Archivo adjunto'
            }else{
                this.fileValidate = false
                this.fileValidateText = 'Archivo no válido'
            }
            
            this.files = formData            
        },
    },
    computed:{
        AllInputsRight(){
            if(this.names.length > 2 &&
            this.first_last_name.length > 2 && 
            this.document_number.length >= 8 &&
            this.email.length > 4 &&            
            this.mobile.length == 9 &&
            this.mobile_operator.length > 2 &&            
            this.whereSendMail != null &&
            this.detail.length > 3){
                
                return true;
            }else{
                return false;
            }
        },      
         isAdult(){
             if(this.selectedAge){
                 this.youryoung = true;
                if(this.selectedDoc_agent != null && 
                this.document_number_agent.length >= 8 &&
                this.first_last_name_agent.length > 2 &&
                this.names_agent.length > 2){
                    return true;
                }else{
                    return false;
                }
             }else{
                 this.youryoung = false
                 return true
             }
          
        },
        isBusiness(){
            if(this.is_a_business){
                if(this.ruc_business.length > 9 &&
                   this.business_name.length > 2){
                    return true;
                }else{
                    return false;
                }
            }else{
                return true;
            }
        }
    },
    data(){
        return{
            messageNotification:'', 
            nameClaimer:'',    
            loading:false,       
            first_last_name_required:true,
            fileValidate:true,
            isRequired:false,
            serviceSelected:false,
            ifNotBusinessSelected:false,
            ifSelectedCard:false,
            if_business:false,
            fileValidateText:'Archivo adjunto',
            maxLengthDocSelected:'',
            maxLengthDocRepresentSelected:'',
            textServices:'Servicio *',
            your_code:'XXXXXXXXXXXX',
            sendtext:'Enviar',
            canSendit:false,
            AllInputs:false,
            selectedAge:null,
            youryoung:false,
            isyoung:false,
            youngSelected:null,
            selectedreClaim:null,
            ifSelectedreclaim:false,
            is_a_business:null,
            selectedDoc:null,
            selectedDoc_agent:null,
            whereSendMail:null,
            selectedClaim:null,
            names:'',
            first_last_name:'',
            second_last_name:'',
            document_number:'',
            names_agent:'',
            first_last_name_agent:'',
            second_last_name_agent:'',
            document_number_agent:'',
            email:'',
            telephone:'',
            mobile:'',
            mobile_operator:null,
            current_address:'',
            reference:'',
            send_to_email:'',
            send_to_card:'',
            service:'',
            is_claim:false,
            is_complaint:false,
            detail:'',
            files:'',
            optionsClaim: [
                { text: 'Servicio', value: null,disabled:true},                
                { text: 'Email', value: 'email' },
                { text: 'Carta', value: 'card' },
            ],
            optionsAge: [
                { text: 'Si', value: true },
                { text: 'No', value: false },                
            ],
            optionsreClaim: [
                { text: 'Reclamo *', value: 'claim' },
                { text: 'Queja *', value: 'complaint' },                
            ],
            optionsRepresent: [
                { text: 'Si', value: true },
                { text: 'No', value: false },                
            ],
            optionsDoc:[
                { value: null, text: 'Tipo de documento *',disabled:true },
                { value: 'DNI', text: 'DNI' },
                { value: 'CE', text: 'CE' },                
                { value: 'PASSPORT', text: 'Pasaporte' },   
            ],
            optionOperator:[
                {value:null,text:'Operador *',disabled:true},
                {value:'BITEL',text:'Bitel'},
                {value:'CLARO',text:'Claro'},
                {value:'ENTEL',text:'Entel'},
                {value:'MOVISTAR',text:'Movistar'}
            ],
            optionsSendMail:[
                { value: 'email', text: 'E-mail' },
                { value: 'direction-card', text: 'Carta en su dirección' },
            ]
        }
    }
}
</script>

<style lang="scss">
.service-dropdown{
    background-color: white;
    color:#001D85;
    text-align: left;
    width:100%;
    position: absolute;    
    border-radius: 5px;
    overflow: hidden;    
    z-index: 10;    
    &.invalid-dropdown{
        border:1px solid #F142AF;
    }
    img{
        padding-top:10px;
        width:19px;
        height:20px;
    }
    .btn{
        color:#001D85;
        font-family: "Barlow";
        font-weight: 600;
        width:100%;
        display: flex;
        justify-content: space-between;
        padding-top:7px;
        height:45px;
        &:hover,&:active,&:focus{
            outline: hidden;
            box-shadow: inherit;
            text-decoration: none;
        }       
        &.btn-secondary{
            &:after{
            content: "";
            background-image: url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAiIGhlaWdodD0iMTMiIHZpZXdCb3g9IjAgMCAyMCAxMyIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTE4IDJMMTAuMjQ1NCAxMUwyIDIiIHN0cm9rZT0id2hpdGUiIHN0cm9rZS13aWR0aD0iMyIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIi8+Cjwvc3ZnPgo=');
            width: 13px;
            height: 8px;
            background-size: cover;
            display: block;
            position: absolute;
            right: 12px;
            top: 12px;
            transition: 0.3s all;
        }
        &.no-subtheme{
            &:after{
                background-image: inherit;
            }
        }
        &.not-collapsed{
            &:after{
                transform: rotate(180deg);
            }
        }
        }
    }
    .dropdown-radius{
        background-color: #4FC5E9;
        color:#fff;
        border-radius: 0px 0px 8px 8px;
        .card{
            background-color: #4FC5E9;
            color:#fff;
            border:0;
            border-radius: 0;
            .card-body{
                padding:0rem;
                .btn{
                    background-color: transparent;
                    border:0;
                    color:#fff;
                    border-top:1.5px solid #fff;
                    border-bottom:1.5px solid #fff;
                    padding:.5rem 1rem;
                    border-radius: 0;
                    margin-bottom: -1px;
                }
                .subservice{
                    padding:.6rem 1rem;
                    border:0;
                    &:hover{
                        cursor: pointer;
                    }
                }
            }
        }
    }
}
#radio-reclaim{
    @media screen and (max-width:600px){
        display: flex;
        justify-content: space-evenly;
        padding-top:40px;
    }
}
.centering-text{
    @media screen and (max-width:600px) and (orientation:portrait){
        margin:auto;
        margin-bottom:10px;
        font-size:1.3rem;
        padding-top:0!important;
    }
}
.column-radios{
    @media screen and (max-width:600px) and (orientation:portrait){
        margin-left:15px;
    }
    .custom-radio{
        @media screen and (max-width:600px) and (orientation:portrait){
            margin-bottom:15px;
        }
    }
}
.small-text{
    @media screen and (max-width:600px) and (orientation:portrait){
        text-align: center;
        display:block;
    }
}
.the_code{
    background-color:#EDECEC;
    padding:8px 10px;
    width:221px;    
    margin:auto;
    span{
        color:#001D85;
        letter-spacing: 5px;
        text-transform: uppercase;        
        font-weight: 600;
        height:15px;
    }
}
.alert-file-upload{
    position: relative;
    left: 90px;
    top: -25px;
    margin-bottom: -24px;
    @media screen and (min-width:901px)  and (max-width:1025px) and (orientation:landscape){
        left:60px;
    }
    @media screen and (min-width:767px)  and (max-width:769px) and (orientation:portrait){
        left:15px;
    }
    @media screen  and (max-width:500px) {
        width:120px;
        margin-top:15px;
    }
}

.litte-space-msg{
    @media screen and (min-width:1022px)  and (max-width:1025px) and (orientation:landscape){
        padding-top:5px;
    }
    @media screen and (min-width:767px)  and (max-width:769px) and (orientation:portrait){
        padding-top:5px;
    }
}
.service-error{
    position: absolute;
    top:-15px;
}

.invalid-checkbox{
    .custom-radio{
        label{
            color:#F142AF;
        }
    }
}

.overlay-book{
    position: fixed;
    top: 0;
    bottom: 0;
    left: 0;
    right: 0;
    height: 100%;
    width: 100%;    
    transition: .5s ease;
    background-color: #2c2c2c73; 
    display:flex;
    justify-content: center;
    align-items: center;
    z-index: 100;
    .spin{
        display: flex;
        text-align: center;
        margin:auto;
    }
}
</style>