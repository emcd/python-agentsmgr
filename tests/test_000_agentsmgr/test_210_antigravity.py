# vim: set filetype=python fileencoding=utf-8:
# -*- coding: utf-8 -*-

#============================================================================#
#                                                                            #
#  Licensed under the Apache License, Version 2.0 (the "License");           #
#  you may not use this file except in compliance with the License.          #
#  You may obtain a copy of the License at                                   #
#                                                                            #
#      http://www.apache.org/licenses/LICENSE-2.0                            #
#                                                                            #
#  Unless required by applicable law or agreed to in writing, software       #
#  distributed under the License is distributed on an "AS IS" BASIS,         #
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.  #
#  See the License for the specific language governing permissions and       #
#  limitations under the License.                                            #
#                                                                            #
#============================================================================#


''' Assert correct Antigravity coder support. '''


# Tests that exercise the agents-common template and distribution content
# (the rendered mcp_config template, the copier _exclude patterns, and the
# support shim) stay in agents-common with that content.


from . import __


def test_210_antigravity_renderer_is_registered( ):
    renderers = __.cache_import_module( 'agentsmgr.renderers' )
    renderer = renderers.RENDERERS[ 'antigravity' ]
    assert renderer.name == 'antigravity'
    assert renderer.mode_default == 'per-project'
    assert renderer.modes_available == frozenset( ( 'per-project', ) )
    assert renderer.memory_filename == 'AGENTS.md'
    assert renderer.item_types_available == frozenset( )


def test_211_antigravity_renderer_provides_no_project_symlinks(
    tmp_path
):
    # Antigravity consumes the shared .agents symlink and root AGENTS.md;
    # no .antigravity root link exists.
    renderers = __.cache_import_module( 'agentsmgr.renderers' )
    renderer = renderers.RENDERERS[ 'antigravity' ]
    assert tuple( renderer.provide_project_symlinks( tmp_path ) ) == ( )


def test_212_antigravity_resolves_per_project_only( ):
    resolver = __.cache_import_module( 'agentsmgr.resolver' )
    names_default = dict( resolver.resolve_coders( [ 'antigravity' ] ) )
    assert 'antigravity' in names_default
    names_project = dict( resolver.resolve_coders(
        [ 'antigravity' ], mode = 'per-project' ) )
    assert 'antigravity' in names_project
    names_user = dict( resolver.resolve_coders(
        [ 'antigravity' ], mode = 'per-user' ) )
    assert 'antigravity' not in names_user


def test_216_support_scripts_copied_only_for_antigravity( tmp_path ):
    population = __.cache_import_module( 'agentsmgr.population' )
    distribution = tmp_path / 'distribution'
    scripts = (
        distribution / 'per-project' / 'general' / 'scripts' )
    scripts.mkdir( parents = True )
    ( scripts / 'mcp-discover-shim.py' ).write_text(
        '#!/usr/bin/env python3\n', encoding = 'utf-8' )
    target = tmp_path / 'project'
    target.mkdir( )
    attempted, written, entries = (
        population._copy_support_scripts_from_distribution(
            distribution, target, [ 'claude' ], simulate = False ) )
    assert ( attempted, written ) == ( 0, 0 )
    # Ignore entry retained even when deselected: the managed
    # git-exclude block is rebuilt every run.
    assert entries == (
        '.auxiliary/agents/scripts/mcp-discover-shim.py', )
    assert not ( target / '.auxiliary' ).exists( )
    attempted, written, entries = (
        population._copy_support_scripts_from_distribution(
            distribution, target, [ 'antigravity' ],
            simulate = False ) )
    assert attempted == 1
    assert written == 1
    dest = (
        target / '.auxiliary' / 'agents' / 'scripts'
        / 'mcp-discover-shim.py' )
    assert dest.is_file( )
    assert entries == (
        '.auxiliary/agents/scripts/mcp-discover-shim.py', )


def test_217_deselect_leaves_stale_shim_ignored( tmp_path ):
    # Deselect never deletes: the stale shim stays on disk (manual
    # cleanup per the namespace note) but the exact-path ignore entry
    # is retained so it never surfaces as untracked. Same when the
    # distribution no longer carries the source.
    population = __.cache_import_module( 'agentsmgr.population' )
    distribution = tmp_path / 'distribution'
    scripts = (
        distribution / 'per-project' / 'general' / 'scripts' )
    scripts.mkdir( parents = True )
    ( scripts / 'mcp-discover-shim.py' ).write_text(
        '# owned\n', encoding = 'utf-8' )
    target = tmp_path / 'project'
    dest_dir = target / '.auxiliary' / 'agents' / 'scripts'
    dest_dir.mkdir( parents = True )
    ( dest_dir / 'mcp-discover-shim.py' ).write_text(
        '# owned\n', encoding = 'utf-8' )
    attempted, written, entries = (
        population._copy_support_scripts_from_distribution(
            distribution, target, [ 'claude' ], simulate = False ) )
    assert ( attempted, written ) == ( 0, 0 )
    assert ( dest_dir / 'mcp-discover-shim.py' ).is_file( )
    assert entries == (
        '.auxiliary/agents/scripts/mcp-discover-shim.py', )
    # Source disappears upstream: ignore retained regardless.
    ( scripts / 'mcp-discover-shim.py' ).unlink( )
    attempted, written, entries = (
        population._copy_support_scripts_from_distribution(
            distribution, target, [ 'antigravity' ],
            simulate = False ) )
    assert ( attempted, written ) == ( 0, 0 )
    assert entries == (
        '.auxiliary/agents/scripts/mcp-discover-shim.py', )
