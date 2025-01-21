<template>
    <div>
        <div class="users-menu d-none d-lg-flex justify-content-center">
            <ul>
                <li><a href="javascript:;" @click="showTutorial = true">¿Cómo iniciar?</a></li>
                <li :class="showTutorial && step == 0 ? 'active' : null">
                    <NuxtLink to="/sostenibilidad/inclusion-financiera"  exact>¿Qué incluye el Sistema Nacional de Cuentas Nacionales de Inclusión Financiera (CNIF)?</NuxtLink>
                </li>
                <li :class="showTutorial && step == 1 ? 'active' : null">
                    <NuxtLink to="/sostenibilidad/inclusion-financiera/explorador" exact>Explora los datos</NuxtLink>
                </li>
                <!-- <li :class="showTutorial && step == 2 ? 'active' : null" v-show="false"><a target="_blank" href="https://centroatencionasbanc.freshdesk.com/support/tickets/new?ticket_form=formulario_persona_jur%C3%ADdica">Contacto y buzón de sugerencias</a></li> -->
                <li :class="showTutorial && step == 2 ? 'active' : null">
                    <NuxtLink to="/sostenibilidad/inclusion-financiera/foro"     exact >Foro</NuxtLink>
                </li>
                <li :class="showTutorial && step == 3 ? 'active' : null">
                    <NuxtLink to="/sostenibilidad/inclusion-financiera/columna-utilitaria"  exact>La columna de Zoyla</NuxtLink>
                </li>
            </ul>
        </div>
        <div class="filter-year align-self-center align-self-lg-end text-center p-lg-4 pr-lg-5 ml-auto d-lg-none" style="max-width:max-content">
            <b-button v-b-toggle.inc-f-menu variant="link" style="z-index: 10;"><img src="/images/arrow-down-white.svg" alt=""></b-button>
            <b-collapse id="inc-f-menu" class="mt-2" style="min-width: 16rem;">
                <b-card>                            
                    <b-button size="sm" @click="showTutorial = true" v-b-toggle.inc-f-menu >¿Cómo iniciar?</b-button>
                    <b-button size="sm" to="/sostenibilidad/inclusion-financiera" >¿Qué incluye el Sistema Nacional de Cuentas Nacionales de Inclusión Financiera?</b-button>  
                    <b-button size="sm" to="/sostenibilidad/inclusion-financiera/explorador">Explora los datos</b-button>
                    <!-- <b-button size="sm" to="/inclusion-financiera/contacto" v-show="false">Contacto y buzón de sugerencias</b-button>    -->
                    <b-button size="sm" to="/sostenibilidad/inclusion-financiera/foro">Foro</b-button>   
                    <b-button size="sm" to="/sostenibilidad/inclusion-financiera/columna-utilitaria">La columna de Zoyla</b-button>                                      
                </b-card>                                                                               
            </b-collapse>
        </div>
        <div v-if="showTutorial" class="backdrop-tutorial"></div>
        <div class="steps-tutorial" v-if="showTutorial" :class="'step-'+step">
            <img class="arrow d-none d-sm-block" :src="'/images/arrow-white-'+step+'.png'">
            <img class="arrow d-sm-none" :src="'/images/arrow-white-responsive.png'">
            <div class="card-text">
                <img class="close" src="/images/icon-close.svg" @click="showTutorial = false; step = 0">
                <VueSlickCarousel @afterChange="stepChange" ref="slickTutorial" :arrows="false" :dots="true" 
                        :autoplay="true"  :autoplaySpeed="5000" :infinite="false" >
                    <div class="d-flex flex-column h-100">
                        <h6>¿Qué es?</h6>
                        <p>En esta sección encontrarás los conceptos claves del Sistema Nacional de Cuentas de Inclusión Financiera.</p>
                    </div>
                    <div class="d-flex flex-column h-100">
                        <h6>Explora los datos</h6>
                        <p>En esta sección puedes consultar los indicadores que muestran datos de diversas temáticas.</p>
                    </div>
                    <div class="d-flex flex-column h-100">
                        <h6>Foro</h6>
                        <p>Ingresa y comparte temas de interés sobre Inclusión Financiera.</p>
                    </div>
                    <div class="d-flex flex-column h-100">
                        <h6>La columna de Zoyla</h6>
                        <p>Revisa la columna de Inclusión y Educación Financiera de Zoyla Chamba.</p>
                    </div>
                </VueSlickCarousel>
            </div>
        </div>
    </div>
</template>
<script>
import { Pagination } from 'swiper'
export default {
    data() {
        return {
            step: 0,
            showTutorial: false
        }
    },
    setup() {
      return {
        modules: [Pagination]
      }
    },
    methods: {
        stepChange() {
            this.step = this.$refs.slickTutorial.$refs.innerSlider.currentSlide;
        },
    }
}
</script>
<style lang="scss">
    .users-menu {
        margin-bottom: 2rem;
        ul {
            display: flex;
            list-style: none;
            padding: 0;
            justify-content: space-around;
            align-items: center;
            li {
                position: relative;
                padding: 10px 14px;
                border-radius: 40px;
                a {
                    color: #fff;
                    font-size: 14px;
                    font-weight: 600;
                    text-decoration: none;
                    padding-bottom: 5px;
                    &.nuxt-link-active {
                        border-bottom: 1px solid #fff;
                    }
                }
                &.active {
                    background: #1352c9;
                    z-index: 6;
                }
            }
        }
        @media screen and  (min-width:601px) {
            ul li {
                text-align: center;
                line-height: 1;
                a {
                    padding-bottom: 0;
                }
            }
        }
        @media screen and (min-width:601px)  and (max-width:992px) {
            margin-left: -8%;
            margin-right: -8%;
            ul {
                li {
                    padding: 4px 8px 8px;
                    a {
                        font-size: 11px;
                    }
                }
            }

        }
    }
    .steps-tutorial {
        z-index: 6;
        position: absolute;
        display: flex;
        align-items: flex-start;
        left: calc(50% - 10rem);
        top: 15rem;
        transition: .5s;
        &.step-1 {
            flex-direction: row-reverse;
            left: calc(50% - 9rem);
            .arrow {
                top: -2rem;
                margin-right: 0;
                margin-left: 3rem;
            }
        }
        &.step-2 {
            flex-direction: row-reverse;
            left: calc(50% - 4rem);
            top: 20rem;
            .arrow {
                top: -8rem;
                margin-right: 0;
                margin-left: 1rem;
            }
        }
        &.step-3 {
            flex-direction: row-reverse;
            left: calc(50% - 1rem);
            top: 15.5rem;
            .arrow {
                top: -4rem;
                margin-right: 0;
                margin-left: 1rem;
            }
        }
        @media screen and (min-width:601px)  and (max-width:992px) {
            top: 9.5rem;
            &.step-1 {
                left: calc(50% - 12rem);
            }
            &.step-2 {
                left: calc(50% - 9.5rem);
                top: 12rem;
            }
        }
        .arrow {
            position: relative;
            top: -1rem;
            margin-right: 12px;
        }
        .card-text {
            border-radius: 30px 5px;
            padding: 20px 12px;
            background: #FFDC00;
            width: 258px;
            text-align: center;
            color: #001D85;
            position: relative;
            .close {
                opacity: 1;
                position: absolute;
                right: -1.2rem;
                top: 0;
                width: 14px;
                cursor: pointer;
            }
            h6 {
                font-size: 14px;
                font-weight: 700;
                margin-bottom: 0;
            }
            p {
                font-size: 12px;
                font-weight: 500;
                line-height: 1;
                margin-bottom: 6px;
                flex: 1;
                display: flex;
                align-items: center;
                justify-content: center;
            }
        }
        .slick-slider {
            padding-bottom: 0;
        }
        .slick-dots li,
        .slick-dots li button {
            padding: 0;
            width: 8px !important;
        }
        .slick-dots li {
            padding: 0;
            button:before {
                width: 8px !important;
                height: 8px !important;
                border-radius: 50%;
                background: #001D85;
                opacity: 1;
            }
            &.slick-active button:before {
                background: #F142AF;
            }
        }
        @media screen and (max-width:600px) {
            left: 0 !important;
            right: 0 !important;
            flex-direction: column !important;
            align-items: center;
            top: 5rem !important;
            .arrow {
                right: -5rem !important;
                top: -1rem !important;
                margin-right: 0 !important;
                margin-left: 0 !important;
            }
        }
    }
    #inc-f-menu .btn-secondary {
        text-transform: none !important;
    }
    .backdrop-tutorial {
        background: rgba(0, 0, 0, 0.50);
        position: fixed;
        width: 100%;
        height: 100%;
        top: 0;
        left: 0;
        z-index: 5;
    }
</style>

