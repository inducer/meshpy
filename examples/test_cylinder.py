def main():
    from meshpy.geometry import (
        GeometryBuilder,
        generate_surface_of_revolution,
    )
    from meshpy.tet import MeshInfo, build

    r = 1
    ell = 1

    rz = [(0, 0), (r, 0), (r, ell), (0, ell)]

    geob = GeometryBuilder()
    geob.add_geometry(
        *generate_surface_of_revolution(rz, radial_subdiv=20, ring_markers=[1, 2, 3])
    )

    mesh_info = MeshInfo()
    geob.set(mesh_info)

    mesh = build(mesh_info, max_volume=0.01)
    mesh.write_vtk("cylinder.vtk")

    with open("cylinder.neu", "w", encoding="utf-8") as f:
        mesh.write_neu(
            f,
            {
                1: ("minus_z", 1),
                2: ("outer", 2),
                3: ("plus_z", 3),
            },
        )


if __name__ == "__main__":
    main()
