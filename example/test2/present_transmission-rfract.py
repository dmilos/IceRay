#!/usr/bin/env python3

import time
import math
import os
import sys

import IceRayPy
import render


os.system('color')

running_in_visual_studio = "VisualStudioVersion" in os.environ
dll_path = IceRayPy.system.SearchCDLL( P_preferDebug = running_in_visual_studio )
if 0 != len( dll_path ):
    I_dll = IceRayPy.system.LoadCDLL( dll_path )
else:
    print("Can not find DLL")
    time.sleep(200)
    exit()


I_picture ={}
I_picture[ 'width']  = int( 800 )
I_picture['height']  = int( 600 )
I_picture['aspect']  = I_picture['width'] / I_picture['height']
I_picture['watermark'] = ""
I_picture['folder'] = './_out'
I_picture['extension'] = 'png'
I_picture['overwrite'] = False

I_begin = 120
if( 1 < len( sys.argv ) ):
    I_begin = int( sys.argv[1] )
I_step = 361
if( 2 < len( sys.argv ) ):
    I_step = int( sys.argv[2] )
if( 3 < len( sys.argv ) ):
    I_picture[  'width' ] = int( sys.argv[3] )
    I_picture[ 'height' ] = int( I_picture[ 'width'] / I_picture['aspect'] )
if( 4 < len( sys.argv ) ):
    I_picture[ 'height'] = int( sys.argv[4] )

try:
    os.mkdir( "_out" )
except OSError as e:
    pass


I_picture['index'] = 0
I_picture['time']  = 0

I_picture['window'] = {}
I_picture['window']['A'] = {}
I_picture['window']['A']['x'] = 0
I_picture['window']['A']['y'] = 0
I_picture['window']['B'] = {}
I_picture['window']['B']['x'] = I_picture['width']
I_picture['window']['B']['y'] = I_picture['height']

I_scene = {}
I_scene['room']       = 'C-close'
I_scene['camera']     = 'F-persp'
I_scene['geometry']   = 'Q-sphere'
I_scene['medium']     = 'trans'
I_scene['pigment']    = 'I-ALP'
I_scene['light']      = 'chand-nine'
I_scene['decoration'] = 'plate'


import library_room
import library_camera
import library_light
import library_pigment
import library_medium
import library_geometry
import library_decoration
import library_path


I_inventory= {}
I_inventory['room']       = library_room.list
I_inventory['camera']     = library_camera.list
I_inventory['geometry']   = library_geometry.list
I_inventory['medium']     = library_medium.list
I_inventory['pigment']    = library_pigment.list
I_inventory['light']      = library_light.list
I_inventory['decoration'] = library_decoration.list

I_config  = {}
I_config['room']     = {}
I_config['camera']   = {}
I_config['pigment']  = {}
I_config['light']    = {}
I_config['light']['sample']   = 1
I_config['decoration']   = {}
I_config['geometry'] = {}
I_config['composer'] = {}
I_config['composer']['ray-trace']={}
I_config['composer']['ray-trace']['depth'] = 12
I_config['composer']['ray-trace']['trash'] = 1.0/10000.0
I_config['composer']['ray-trace']['next'] = 17000
I_config['composer']['manager'] = {}
I_config['composer']['manager']['pixel'] = {}
I_config['composer']['manager']['pixel']['type'] = 'grid' #!< { 'center', 'grid', 'random', 'sobol', 'TODO-vdc' }
I_config['composer']['manager']['pixel']['size'] = 1
I_config['composer']['hot'] = {}
I_config['composer']['hot']['x'] = 320
I_config['composer']['hot']['y'] = 180

I_config['camera'][    'eye' ] = library_path.looker( 120.0/360.0 )
I_config['camera'][   'view' ] = IceRayPy.type.math.coord.Scalar3D( 0, 0, 0 )
I_config['camera'][ 'aspect' ] = I_picture['aspect']
I_config['camera'][ 'sample' ] = 1
#I_config['camera']['hfov']   = math.radians( 90 )
#I_config['camera']['vfov']   = math.radians( 90 )
I_config['camera']['height']   = 1.0


pigment_refract_list =[
     'T-9-refract-fresnel'           ,
     'T-A-refract-Snell'             ,
     'T-B-refract-schlick'           ,

     'T-B-refract-Vacuum'           ,
     'T-B-refract-Air'              ,

     'T-C-refract-MgSO4_7H2O'                   ,
     'T-D-refract-Na2B4O5__OH_4_8H2O'           ,
     'T-E-refract-NaCaB5O6_OH_6_5H2O'           ,
     'T-F-refract-KAl2_AlSi3O10__F_OH_2'        ,
     'T-G-refract-K_Mg_Fe_3_AlSi3O10__F_OH_2'   ,
     'T-H-refract-Al2SiO4_F_OH_2'               ,
     'T-I-refract-Mg_Fe_2SiO4'                  ,
     'T-B-refract-CaTiO3'                       ,

     'T-B-refract-BaB2O4'                       ,
     'T-B-refract-Be3Al2_SiO3_6'                ,
     'T-B-refract-CaCO3'                        ,
     'T-B-refract-H2O'                          ,
     'T-B-refract-H2O_ice'                      ,
     'T-B-refract-LiNbO3'                       ,
     'T-B-refract-MgF2'                         ,
     'T-B-refract-SiO2'                         ,
     'T-B-refract-Al2O3'                        ,
     'T-B-refract-TiO2'                         ,
     'T-B-refract-Al2O3'                        ,
     'T-B-refract-SiC'                          ,
     'T-B-refract-Tourmaline'                   ,
     'T-B-refract-ZrSiO4_hight'                 ,
     'T-B-refract-ZrSiO4_low'                   ,
 ]

pigment_refract_shortlist =[
     'T-9-refract-fresnel'           ,
     'T-A-refract-Snell'             ,
     'T-B-refract-schlick'           ,
 ]

geometry_list =[
    'F-box',
    'S-torus',
    'Q-sphere',
    'T-lensCS',
    'T-lensCP',
    'T-lensVS',
    'T-lensVP'
]
geometry_short_list =[
    'F-box',
    'S-torus',
    'Q-sphere',
]


I_config['pigment']['specular']  = IceRayPy.type.color.RGB( 1, 0.1, 0.01 )

for index in range( I_begin, 360, I_step ):
    I_config['camera'][ 'eye' ] = library_path.looker( index/360.0 )
    I_picture['index'] = index
   #I_picture['prefix'] = "%04i"%(index)
    for geometry_name in geometry_short_list :
        I_scene['geometry']= geometry_name
        for pigment_name in pigment_refract_shortlist :
            I_picture['watermark'] = pigment_name
            I_scene['pigment']= pigment_name
            render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


#for index in range( I_begin, 360, I_step ):
#    I_config['camera'][ 'eye' ] = library_path.looker( index/360.0 )
#    I_picture['index'] = index
#   #I_picture['prefix'] = "%04i"%(index)
#    for geometry_name in geometry_list :
#        I_scene['geometry']= geometry_name
#        for pigment_name in pigment_refract_list :
#            I_picture['watermark'] = pigment_name
#            I_scene['pigment']= pigment_name
#            render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


import os
def prepare_readme():

    I_map={
        'C-close_F-persp_Q-sphere_trans_T-9-refract-fresnel_chand-nine_0120'  : 'material_transmission_refract_fresnel-sphere' ,
        'C-close_F-persp_F-box_trans_T-B-refract-schlick_chand-nine_0120'     : 'material_transmission_refract_schlick-box' ,
        'C-close_F-persp_Q-sphere_trans_T-B-refract-schlick_chand-nine_0120'  : 'material_transmission_refract_schlick-sphere' ,
        'C-close_F-persp_S-torus_trans_T-B-refract-schlick_chand-nine_0120'   : 'material_transmission_refract_schlick-torus' ,
        'C-close_F-persp_Q-sphere_trans_T-A-refract-Snell_chand-nine_0120'    : 'material_transmission_refract_snell-sphere'
    }

    I_ext = I_picture['extension']
    for  source, target in I_map.items()  :
        try:
            I_source = I_picture['folder'] +'/'+ source + '.' + I_ext
            I_target = I_picture['folder'] +'/'+ target + '.' + I_ext
            os.rename( I_source , I_target )
        except OSError as error:
            #print( f"Could not rename file: {error}" )
            print( f"E: \033[92m{I_target}\033[0m <- \033[91m{I_source}\033[0m" )


prepare_readme()
