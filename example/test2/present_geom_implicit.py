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
I_scene['geometry']   = 'vacuum'
I_scene['medium']     = 'trans'
I_scene['pigment']    = 'I-ALP'
I_scene['light']      = 'chand-nine'
I_scene['decoration'] = 'grid'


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
I_config['composer']['hot']['x'] = 256
I_config['composer']['hot']['y'] = 192

I_config['camera'][    'eye' ] = library_path.looker( 120.0/360.0 )
I_config['camera'][   'view' ] = IceRayPy.type.math.coord.Scalar3D( 0, 0, 0 )
I_config['camera'][ 'aspect' ] = I_picture['aspect']
I_config['camera'][ 'sample' ] = 1
#I_config['camera']['hfov']   = math.radians( 90 )
#I_config['camera']['vfov']   = math.radians( 90 )
I_config['camera']['height']   = 1.0

geometry_list = [
     'E-implicit'
  ]

I_config['composer'] = {}
I_config['composer']['hot'] = {}
I_config['composer']['hot']['x'] = 1280
I_config['composer']['hot']['y'] = 145

I_scene['geometry']= 'E-implicit'

for index in range( I_begin, 360, I_step ):
    I_config['camera'][ 'eye' ] = library_path.looker( index/360.0 )
    I_picture['index'] = index
   #I_picture['prefix'] = "%04i"%(index)

    I_picture['prefix']='sphere_'
    I_config['geometry']['expression'] = 'sqrt(x*x+y*y+z*z)-1'
    I_picture['watermark'] = I_config['geometry']['expression']
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-2.00,-2.00,-2.00),IceRayPy.type.math.coord.Scalar3D(+2.00,+2.00,+2.00) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1.00,-1.00,-1.00),IceRayPy.type.math.coord.Scalar3D(+1.00,+1.00,+1.00) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    I_picture['prefix']='torus_'
    I_config['geometry']['expression']='R=0.5;r=0.5;L=(x*x+y*y+z*z+R*R-r*r);L*L-4*R*R*(x*x+y*y)'
    I_picture['watermark'] = I_config['geometry']['expression']
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1.00,-1.00,-1.00),IceRayPy.type.math.coord.Scalar3D(+1.00,+1.00,+1.00) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1.00,-1.00,-1.00),IceRayPy.type.math.coord.Scalar3D(+1.00,+1.00,+1.00) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    I_picture['prefix']='ccc_'
    I_config['geometry']['expression']= 'cos(x)+cos(y)+cos(z)'
    I_picture['watermark']            = I_config['geometry']['expression']
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-6,-6,-6),IceRayPy.type.math.coord.Scalar3D(+6,+6,+6) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    I_picture['prefix']='mmm_'
    I_picture['watermark'] = 'mmm'
    #I_config['geometry']['expression']='max(max(max(x-1/y,x-1/z),max(y-1/x,y-1/z)),max(z-1/x,z-1/y))-1'
    I_config['geometry']['expression']='t_xy=x-1/y;t_yx=y-1/x;t_xz=x-1/z;t_zx=z-1/x;t_yz =y-1/z;t_zy =z-1/y;f0_xy = max( t_xy, t_yx );f0_xz = max( t_xz, t_zx );f0_yz = max( t_yz, t_zy );final = max( max( f0_xy, f0_xz ), f0_yz )-1;'
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-2.5,-2.5,-2.5),IceRayPy.type.math.coord.Scalar3D(+2.5,+2.5,+2.5) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    I_picture['prefix']='heart_'
    I_picture['watermark'] = 'heart'
    I_config['geometry']['expression']='pow( x*x + (9/4)*y*y + z*z - 1, 3 ) - x*x*z*z*z - (9/80)*y*y*z*z*z'
    #I_config['geometry']['expression']='( x*x + (9/4)*y*y + z*z - 1)^3 - x*x*z*z*z - (9/200)*y*y*z*z*z'
    #I_config['geometry']['expression']='pow( x*x + (9/4)*y*y + z*z - 1, 3) - x*x*z*z*z - (9/200)*y*y*z*z*z'
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-2.5,-2.5,-2.5),IceRayPy.type.math.coord.Scalar3D(+2.5,+2.5,+2.5) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    I_picture['prefix']='cloud_'
    I_picture['watermark'] = 'cloud'
    I_config['geometry']['expression']='x*x+y*y+z*z-1+0.5*(x*x*x*x-3*x*x*y*y+y*y*y*y)*sin(4*z)'
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-10.00,-10.00,-10.00),IceRayPy.type.math.coord.Scalar3D(+10.0,+10.0,+10.0) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-19.5,-19.5,-4.5),IceRayPy.type.math.coord.Scalar3D(+19.5,+19.5,+4.5) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    I_picture['prefix']='wave_'
    I_config['geometry']['expression']='z-sin(sqrt(x*x+y*y)+atan2(y,x))'
    I_picture['watermark'] = I_config['geometry']['expression']
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-19.5,-19.5,-6.5),IceRayPy.type.math.coord.Scalar3D(+19.5,+19.5,+6.5) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

import os
def prepare_readme():

    I_map={
        'ccc_C-close_F-persp_E-implicit_trans_I-ALP_chand-nine_0120'    : 'geometry_implicit_ccc' ,
        'cloud_C-close_F-persp_E-implicit_trans_I-ALP_chand-nine_0120'  : 'geometry_implicit_cloud' ,
        'heart_C-close_F-persp_E-implicit_trans_I-ALP_chand-nine_0120'  : 'geometry_implicit_heart' ,
        'mmm_C-close_F-persp_E-implicit_trans_I-ALP_chand-nine_0120'    : 'geometry_implicit_mmm' ,
        'sphere_C-close_F-persp_E-implicit_trans_I-ALP_chand-nine_0120' : 'geometry_implicit_sphere' ,
        'torus_C-close_F-persp_E-implicit_trans_I-ALP_chand-nine_0120'  : 'geometry_implicit_torus' ,
        'wave_C-close_F-persp_E-implicit_trans_I-ALP_chand-nine_0120'   : 'geometry_implicit_wave' ,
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
    pass


prepare_readme()

#done!