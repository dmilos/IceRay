
set( INFO_PREFIX "cdll" )

message( STATUS "${INFO_PREFIX}::COMPONENT_NAME_BARE:          ${COMPONENT_NAME_BARE}" )
message( STATUS "${INFO_PREFIX}::CMAKE_CXX_FLAGS:              ${CMAKE_CXX_FLAGS}" )
message( STATUS "${INFO_PREFIX}::CMAKE_C_FLAGS:                ${CMAKE_C_FLAGS}" )
message( STATUS "${INFO_PREFIX}::SOLUTION_INSTALLDIR_BINDIR:   ${SOLUTION_INSTALLDIR_BINDIR}" )
message( STATUS "${INFO_PREFIX}::CMAKE_INSTALL_PREFIX:         ${CMAKE_INSTALL_PREFIX}" )
message( STATUS "${INFO_PREFIX}::COMPONENT_NAME_OUTPUT:        ${COMPONENT_NAME_OUTPUT}" )
message( STATUS "${INFO_PREFIX}::CMAKE_CXX_COMPILER_ID:        ${CMAKE_CXX_COMPILER_ID}" )
message( STATUS "${INFO_PREFIX}::CMAKE_SYSTEM_NAME:            ${CMAKE_SYSTEM_NAME}" )
message( STATUS "${INFO_PREFIX}::CMAKE_SYSTEM_PROCESSOR:       ${CMAKE_SYSTEM_PROCESSOR}" )

get_target_property(compile_options ${COMPONENT_NAME_BARE} COMPILE_OPTIONS)
message( STATUS "${INFO_PREFIX}::COMPILE_OPTIONS:   ${compile_options}" )

get_target_property(link_libraries ${COMPONENT_NAME_BARE} LINK_LIBRARIES)
message( STATUS "${INFO_PREFIX}::LINK_LIBRARIES:   ${link_libraries}" )

get_target_property( target_includes ${COMPONENT_NAME_BARE} INCLUDE_DIRECTORIES )
message(STATUS "${INFO_PREFIX}::INCLUDE_DIRECTORIES ${target_includes}" )

get_target_property( target_libfiles ${COMPONENT_NAME_BARE} LINK_LIBRARIES )
message(STATUS "${INFO_PREFIX}::LINK_LIBRARIES ${target_libfiles}" )

get_target_property( target_libdirs ${COMPONENT_NAME_BARE} LINK_DIRECTORIES )
message(STATUS "${INFO_PREFIX}::LINK_DIRECTORIES ${target_libdirs}" )
