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
I_picture['overwrite'] = True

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
    os.mkdir( I_picture['folder'] )
except OSError as e:
    print( f"E: \033[92m  Unable to create folder {I_picture['folder']}\033[0m " )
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
I_scene['room']       =  'C-close' # 'V-vacuum'
I_scene['camera']     = 'F-persp'
I_scene['geometry']   = 'vacuum'
I_scene['medium']     = 'trans'
I_scene['pigment']    = 'T-B-refract-H2O'   #'I-ambient' # 'I-ALP' 'T-C-refract-Vacuum' 'I-Lambert' 'T-C-refract-Air'
I_scene['light']      =  'chand-nine' # 'point'
I_scene['decoration'] =  'grid'#'vacuum'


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
I_config['composer']['hot'] = {}
I_config['composer']['hot']['x'] = 192
I_config['composer']['hot']['y'] = 145

I_config['camera'][    'eye' ] = library_path.looker( 120.0/360.0 )
I_config['camera'][   'view' ] = IceRayPy.type.math.coord.Scalar3D( 0, 0, 0 )
I_config['camera'][ 'aspect' ] = I_picture['aspect']
I_config['camera'][ 'sample' ] = 1
#I_config['camera']['hfov']   = math.radians( 90 )
#I_config['camera']['vfov']   = math.radians( 90 )
I_config['camera']['height']   = 0.75

geometry_list = [
     #'L-B-solo-f',
     #'L-B-solo-u',
     #'L-B-pair',
     #'L-B-triangle',
     #'L-B-tetra',
     #'L-B-cube',
     #'L-B-hex',
     #'L-B-cylinder',
     #'L-B-T-A-cross-D',
     #'L-B-T-A-cross-T',
     #'L-B-T-A-us',
     #'L-B-T-A-two',
     'L-B-T-A-droplet',
   ]

I_config['pigment']['albedo']        = IceRayPy.type.color.RGB( 0.5, 0.5, 0.5 )
I_config['pigment']['transparency']  = IceRayPy.type.color.RGB( 0.5, 0.5, 0.5 )
I_picture['watermark'] = ""

for index in range( I_begin, 360, I_step ):
    I_config['camera'][ 'eye' ] = library_path.looker( index/360.0 )
    I_picture['index'] = index
   #I_picture['prefix'] = "%04i"%(index)

    for geometry_name in geometry_list :
        I_scene['geometry'] = geometry_name
        #I_picture['watermark'] = geometry_name
        #I_picture['prefix'] = "%04i"%(index)


        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )


## BUG
#for index in range( 243, 330, I_step ):
#    I_config['camera']['eye'] = library_path.looker( 7.25/360.0 )
#    I_picture['index'] = index
#    I_picture['prefix'] = "%04i"%(index)
#    I_config['light']['center'] = IceRayPy.type.math.coord.Scalar3D( 3*math.cos( 2*3.14* index/360.0  ), 3*math.sin( 2*3.14* index/360.0 ), -1 )
#    for item in geometry_list :
#        I_picture['watermark'] = item
#        I_scene['geometry']= item
#        render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

import os
def prepare_readme( P_map, P_ext ):

    for  source, target in P_map.items()  :
        try:
            I_source = I_picture['folder'] +'/'+ source + '.' + P_ext
            I_target = I_picture['folder'] +'/'+ target + '.' + P_ext
            os.rename( I_source , I_target )
        except OSError as error:
            #print( f"Could not rename file: {error}" )
            print( f"E: \033[92m{I_target}\033[0m <- \033[91m{I_source}\033[0m" )
    pass

I_pigment = I_scene['pigment']
I_light  = I_scene['light']
I_map={
    'C-close_F-persp_L-B-cube_trans_'      +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_cube' ,
    'C-close_F-persp_L-B-cylinder_trans_'  +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_cyl-sph' ,
    'C-close_F-persp_L-B-hex_trans_'       +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_hex' ,
    'C-close_F-persp_L-B-pair_trans_'      +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_pair' ,
    'C-close_F-persp_L-B-solo-f_trans_'    +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_solo-f' ,
    'C-close_F-persp_L-B-solo-u_trans_'    +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_solo-u' ,
    'C-close_F-persp_L-B-T-A-two_trans_'   +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_two' ,
    'C-close_F-persp_L-B-T-A-us_trans_'    +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_us' ,
    'C-close_F-persp_L-B-tetra_trans_'     +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_tetra' ,
    'C-close_F-persp_L-B-triangle_trans_'  +I_pigment+'_'+I_light+'_0120'     : 'geometry_blobby_triangle' ,
    'C-close_F-persp_L-B-T-A-cross-D_trans_'  +I_pigment+'_'+I_light+'_0120'  : 'geometry_blobby_cyl-2' ,
    'C-close_F-persp_L-B-T-A-cross-T_trans_'  +I_pigment+'_'+I_light+'_0120'  : 'geometry_blobby_cyl-3'

}
I_ext = I_picture['extension']

prepare_readme( I_map, I_ext )
