cmake_minimum_required(VERSION 3.10)

include( "./config.cmake" )
include( "./install.cmake" )

set( ICERAY_CORE_DLL_PROJECT_NAME_FULL         ${COMPONENT_NAME_BARE} CACHE INTERNAL "" )


set( directory__root "${CMAKE_CURRENT_SOURCE_DIR}/../../.." )

set( directory_include          "${directory__root}/src" )
set( directory_source           "${directory__root}/src" )
set( directory_submodule__root  "${directory__root}/submodule" )
set( directory_temp             "${directory__root}/temp" )
set( directory_obj              "${directory_temp}/${directory_output}/obj" )
set( directory_lib              "${directory_temp}/${directory_output}/lib" )
set( directory_pdb              "${directory_temp}/${directory_output}/pdb" )
set( directory_dll              "${directory_temp}/${directory_output}/dll" )

#Internal variables
set( hpp_file_list    "./hpp.lst.txt" )

#Processing
set( SOURCE_HPP "" )
#file( STRINGS ${hpp_file_list} FILE_LIST )
file( GLOB_RECURSE SOURCE_HPP "${directory_source}/IceRay/main/interface/c/*.hpp")
source_group( TREE "${directory_include}/" PREFIX "Header Files\\${COMPONENT_NAME_BARE}" FILES ${SOURCE_HPP} )

set( cpp_file_list    "./cpp.lst.txt" )
set( SOURCE_CPP "" )
file( STRINGS ${cpp_file_list} FILE_LIST )
foreach(file_item IN LISTS FILE_LIST )
  list( APPEND SOURCE_CPP "${directory_source}/${file_item}")
endforeach(file_item)

source_group( TREE "${directory_source}" FILES ${SOURCE_CPP} )


if ( CMAKE_COMPILER_IS_GNUCC )
    set(CMAKE_CXX_FLAGS  "${CMAKE_CXX_FLAGS} -Wall")
endif()
if ( MSVC )
     set(CMAKE_CXX_FLAGS  "${CMAKE_CXX_FLAGS} /wd4624  ")
    #set(CMAKE_CXX_FLAGS  "${CMAKE_CXX_FLAGS} /DICERAY_WINDOWS_USE_GDI")
endif()

set( COMMAND_ARGUMENTS "0 1" )
set( COMMAND_CMD32_DEBUG    "$ENV{prg_python}" )
set( COMMAND_ARG32_DEBUG    ${directory__root}"/example/test2/present_light.py" )
set( COMMAND_CMD32_RELEASE  "$ENV{prg_python}" )
set( COMMAND_ARG32_RELEASE  ${directory__root}"/example/test2/present_light.py" )

set( COMMAND_CMD64_DEBUG    "$ENV{prg_python}" )
set( COMMAND_ARG64_DEBUG    ${directory__root}"/example/test2/present_light.py" )
set( COMMAND_CMD64_RELEASE  "$ENV{prg_python}" )
set( COMMAND_ARG64_RELEASE  ${directory__root}"/example/test2/present_light.py" )


set( COMMAND_ENVIRONMENT_RELEASE "PATH=%PATH%\nPYTHONPATH=%ICERAY_PYTONPATH%" )
set( COMMAND_ENVIRONMENT_DEBUG   "PATH=%PATH%\nPYTHONPATH=%ICERAY_PYTONPATH%" )
configure_file( template.vcxproj.user.in ${CMAKE_BINARY_DIR}/cdll/${COMPONENT_NAME_BARE}.vcxproj.user @ONLY )


add_library( ${COMPONENT_NAME_BARE} SHARED ${SOURCE_CPP} ${SOURCE_HPP}  )

set_target_properties(${COMPONENT_NAME_BARE} PROPERTIES VERSION ${COMPONENT_VERSION__FINAL} )

set_property( TARGET ${COMPONENT_NAME_BARE} PROPERTY CXX_VISIBILITY_PRESET hidden )
set_property( TARGET ${COMPONENT_NAME_BARE} PROPERTY POSITION_INDEPENDENT_CODE ON )
set_property( TARGET ${COMPONENT_NAME_BARE} PROPERTY OUTPUT_NAME "${COMPONENT_NAME_OUTPUT}" )
set_target_properties(${COMPONENT_NAME_BARE} PROPERTIES VERSION ${COMPONENT_VERSION__FINAL} )

if( UNIX OR CMAKE_COMPILER_IS_GNUCC )
    target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -frtti )
    target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -fexceptions )
    target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -Wno-unused-local-typedefs )
    target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -Wno-unused-variable )
    #target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -Wmaybe-uninitialized )

    if( ICERAY_SWITCH_DEBUG )
        #target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -fsanitize=address )
        #target_link_options(    ${COMPONENT_NAME_BARE} PRIVATE -fsanitize=address )
        #set(CMAKE_CXX_FLAGS  "${CMAKE_CXX_FLAGS} -Wall")
        target_compile_definitions( ${COMPONENT_NAME_BARE} PRIVATE DEBUG )
        target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -g )
        target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -rdynamic )
        target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -ggdb )
        target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -g3 )
        target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE -O0 )
        set( CMAKE_CXX_FLAGS  "${CMAKE_CXX_FLAGS} -DDEBUG -g -rdynamic -ggdb -g3 -O0")
    endif()
endif()

if( MSVC )
    if( CMAKE_CXX_COMPILER_ID MATCHES "MSVC" )
        if( ICERAY_WINDOWS_USE_GDI )
            target_compile_definitions(  ${COMPONENT_NAME_BARE}  PRIVATE ICERAY_WINDOWS_USE_GDI=1 )
        endif()
        target_compile_options( ${COMPONENT_NAME_BARE} PUBLIC  /wd4250 )
    endif()

    if( CMAKE_CXX_COMPILER_ID MATCHES "Clang" )
        target_compile_options( ${COMPONENT_NAME_BARE} PUBLIC -Wunused-local-typedef )
        target_compile_options( ${COMPONENT_NAME_BARE} PUBLIC -Wswitch-bool )
    endif()

    #target_compile_options( ${COMPONENT_NAME_BARE} PRIVATE /wd4624 )
    #target_compile_options(     ${COMPONENT_NAME_BARE} PRIVATE /Zp1)
    #target_compile_definitions( ${COMPONENT_NAME_BARE} PRIVATE  $<$<CONFIG:DEBUG>:_SECURE_SCL> )
    #target_compile_definitions( ${COMPONENT_NAME_BARE} PRIVATE  $<$<CONFIG:DEBUG>:_ITERATOR_DEBUG_LEVEL=2> )
    #target_compile_definitions( ${COMPONENT_NAME_BARE} PRIVATE  $<$<CONFIG:DEBUG>:_HAS_ITERATOR_DEBUGGING> )
endif()

target_include_directories( ${COMPONENT_NAME_BARE} PRIVATE "${directory_submodule__root}/color/src")
target_include_directories( ${COMPONENT_NAME_BARE} PRIVATE "${directory_submodule__root}/container/src")
target_include_directories( ${COMPONENT_NAME_BARE} PRIVATE "${directory_submodule__root}/math/src")
target_include_directories( ${COMPONENT_NAME_BARE} PRIVATE "${directory_submodule__root}/memory/src")
target_include_directories( ${COMPONENT_NAME_BARE} PRIVATE "${directory_submodule__root}/PNM/src")
target_include_directories( ${COMPONENT_NAME_BARE} PRIVATE "${directory_submodule__root}/TopLog/src")
target_include_directories( ${COMPONENT_NAME_BARE} PRIVATE "${directory_include}")

target_link_libraries(${COMPONENT_NAME_BARE} PRIVATE ${ICERAY_CORE_LIBRARY_PROJECT_NAME_FULL} )
add_dependencies(     ${COMPONENT_NAME_BARE}         ${ICERAY_CORE_LIBRARY_PROJECT_NAME_FULL} )

install( TARGETS ${COMPONENT_NAME_BARE}         DESTINATION ${SOLUTION_INSTALLDIR_BINDIR}/${COMPONENT_NAME_BARE} )
if( MSVC OR WIN32 )
    install( FILES $<TARGET_PDB_FILE:${COMPONENT_NAME_BARE}>  DESTINATION ${SOLUTION_INSTALLDIR_BINDIR}/${COMPONENT_NAME_BARE} OPTIONAL )
endif()

include( "./epilog.cmake" )
