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
I_picture[ 'width']  = int( 2560*(3.0/4.0) )
I_picture['height']  = int( 1440*(3.0/4.0) )
I_picture['aspect']  = I_picture['width'] / I_picture['height']
I_picture['watermark'] = ""
I_picture['overwrite'] = False

I_begin = 0
if( 1 < len( sys.argv ) ):
    I_begin = int( sys.argv[1] )
    #I_picture[ 'width'] = int( sys.argv[1] )
    #I_picture['height'] = int( I_picture['width'] / I_picture['aspect'] )

I_step = 20
if( 2 < len( sys.argv ) ):
    I_begin = int( sys.argv[1] )

try:
    os.mkdir( "_out" )
except OSError as e:
    pass

I_picture['folder'] = './_out'
I_picture['extension'] = 'pnm'

I_picture['index'] = 0
I_picture['time'] = 0

I_picture['window'] = {}
I_picture['window']['A'] = {}
I_picture['window']['A']['x'] = 0
I_picture['window']['A']['y'] = 0
I_picture['window']['B'] = {}
I_picture['window']['B']['x'] = I_picture['width']
I_picture['window']['B']['y'] = I_picture['height']

I_scene = {}
I_scene['room']       = 'C-close'
I_scene['camera']     =  'F-persp'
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
I_config['pigment']  = {}
I_config['camera']  = {}
I_config['room']   = {}
I_config['light']   = {}
I_config['light']['sample']   = 1
I_config['decoration']   = {}
I_config['geometry']   = {}


#I_picture['watermark']            = 'cos(x)+cos(y)+cos(z)'
#I_config['geometry']['expression']= 'cos(x)+cos(y)+cos(z)'
#I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-6,-6,-6),IceRayPy.type.math.coord.Scalar3D(+6,+6,+6) )
#I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )

#I_picture['watermark'] = 'heart'
#I_config['geometry']['expression']='pow( x*x + (9/4)*y*y + z*z - 1, 3 ) - x*x*z*z*z - (9/80)*y*y*z*z*z'
##I_config['geometry']['expression']='( x*x + (9/4)*y*y + z*z - 1)^3 - x*x*z*z*z - (9/200)*y*y*z*z*z'
#I_config['geometry']['expression']='pow( x*x + (9/4)*y*y + z*z - 1, 3) - x*x*z*z*z - (9/200)*y*y*z*z*z'
#I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1.5,-1.5,-1.5),IceRayPy.type.math.coord.Scalar3D(+1.5,+1.5,+1.5) )
#I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )


g = 1.22074408460575947536 #(math.sqrt(5)+1)/2

g = (math.sqrt(5)+1)/2  #1.6180339887498948482045868343656
p = 1.324717957244746025960908854
c = 1.22074408460575947536
I_config['camera'][ 'eye']   = IceRayPy.type.math.coord.Scalar3D( +c*p*g, +p*g , +g )
I_config['camera']['view']   = IceRayPy.type.math.coord.Scalar3D( 0, 0, 0 )
I_config['camera']['aspect'] = I_picture['aspect']
I_config['camera']['sample'] = 1
#I_config['camera']['hfov']   = math.radians( 90 )
#I_config['camera']['vfov']   = math.radians( 90 )


geometry_list = [
     'E-implicit'
  ]

I_config['composer'] = {}
I_config['composer']['hot'] = {}
I_config['composer']['hot']['x'] = 1280
I_config['composer']['hot']['y'] = 145

I_scene['geometry']= 'E-implicit'

for index in range( I_begin, 360, I_step ):
    I_config['camera']['eye'] = library_path.looker( index/360.0 )
    I_picture['index'] = index

    #I_config['geometry']['expression'] = 'sqrt(x*x+y*y+z*z)-1'
    #I_picture['watermark'] = I_config['geometry']['expression']
    #I_picture['prefix']='sphere'
    #I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1.00,-1.00,-1.00),IceRayPy.type.math.coord.Scalar3D(+1.0,+1.0,+1.0) )
    #I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    #render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    I_picture['prefix']='torus'
    I_config['geometry']['expression']='R=0.5;r=0.5;L=(x*x+y*y+z*z+R*R-r*r);L*L-4*R*R*(x*x+y*y)'
    I_picture['watermark'] = I_config['geometry']['expression']
    I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1.00,-1.00,-1.00),IceRayPy.type.math.coord.Scalar3D(+1.00,+1.00,+1.00) )
    I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1.00,-1.00,-1.00),IceRayPy.type.math.coord.Scalar3D(+1.00,+1.00,+1.00) )
    render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    #I_picture['prefix']='ccc'
    #I_config['geometry']['expression']= 'cos(x)+cos(y)+cos(z)'
    #I_picture['watermark']            = I_config['geometry']['expression']
    #I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-6,-6,-6),IceRayPy.type.math.coord.Scalar3D(+6,+6,+6) )
    #I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    #render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

    #I_picture['prefix']='mmm'
    #I_picture['watermark'] = 'mmm'
    #I_config['geometry']['expression']='max(max(max(x-1/y,x-1/z),max(y-1/x,y-1/z)),max(z-1/x,z-1/y))-1'
    #I_config['geometry']['expression']='t_xy=x-1/y;t_yx=y-1/x;t_xz=x-1/z;t_zx=z-1/x;t_yz =y-1/z;t_zy =z-1/y;f0_xy = max( t_xy, t_yx );f0_xz = max( t_xz, t_zx );f0_yz = max( t_yz, t_zy );final = max( max( f0_xy, f0_xz ), f0_yz )-1;'
    #I_config['geometry']['interval']=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-2.5,-2.5,-2.5),IceRayPy.type.math.coord.Scalar3D(+2.5,+2.5,+2.5) )
    #I_config['geometry'][    'box' ]=IceRayPy.type.math.interval.Scalar3D( IceRayPy.type.math.coord.Scalar3D(-1,-1,-1),IceRayPy.type.math.coord.Scalar3D(+1,+1,+1) )
    #render.doIt( I_dll, I_picture, I_scene, I_inventory, I_config )

import os
def prepare_readme():
    #os.rename( I_picture['folder']+'/'+    'C-close_F-persp_S-torus_trans_T-B-refract-schlick_chand-nine_0000.pnm'       , I_picture['folder']+'/'+'geometry_torus.pnm' )
    pass

prepare_readme()

#done!