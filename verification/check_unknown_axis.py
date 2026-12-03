"""Check the Bell construction and separable benchmark on finite examples."""

from itertools import product

from mpmath import mp


def tensor(left, right):
    return mp.matrix([
        [
            left[i, j] * right[k, l]
            for j, l in product(range(left.cols), range(right.cols))
        ]
        for i, k in product(range(left.rows), range(right.rows))
    ])


def carrier_marginal(pair_state):
    amplitudes = mp.matrix([[pair_state[2 * i + j] for j in range(2)] for i in range(2)])
    return amplitudes * amplitudes.H


def direction_operator(direction):
    x, y, z = direction
    return mp.matrix([[z, x - 1j * y], [x + 1j * y, -z]])


def cross(left, right):
    x, y, z = left
    a, b, c = right
    return mp.matrix([y * c - z * b, z * a - x * c, x * b - y * a])


def check_close(label, actual, expected):
    error = mp.norm(actual - expected)
    if error > mp.mpf("1e-55"):
        raise AssertionError(f"{label}: discrepancy {error}")


def main():
    mp.dps = 100
    qubit_identity = mp.eye(2)
    bell = mp.matrix([1, 0, 0, 1]) / mp.sqrt(2)
    bell_projector = bell * bell.H
    phase_gate = bell_projector - 1j * (mp.eye(4) - bell_projector)
    axes = [
        mp.matrix(axis)
        for axis in [
            [1, 0, 0], [0, 1, 0], [0, 0, 1], [-1, 0, 0], [0, -1, 0], [0, 0, -1]
        ]
    ]
    directions = axes + [
        vector / mp.norm(vector)
        for vector in map(mp.matrix, [[1, -2, 3], [-4, 3, 5], [7, 11, -13]])
    ]
    radii = list(map(mp.mpf, ["0", "1e-20", "0.2", "0.6", "0.9", "1"]))
    for direction, radius in product(directions, radii):
        field = direction_operator(direction)
        gibbs_matrix = mp.expm(-radius * field)
        gibbs = gibbs_matrix / (gibbs_matrix[0, 0] + gibbs_matrix[1, 1])

        shell_angle = mp.asin(mp.tanh(radius)) / 2
        slot = tensor(mp.expm(-1j * shell_angle * field), qubit_identity)
        check_close("exact Gibbs output on a shell", carrier_marginal(phase_gate * slot * bell), gibbs)
        p_plus = mp.exp(-radius) / (2 * mp.cosh(radius))
        p_minus = mp.exp(radius) / (2 * mp.cosh(radius))
        root_fidelity = 2 * mp.sqrt(p_plus * p_minus)
        check_close("antipodal Bures angle", mp.acos(root_fidelity), 2 * shell_angle)

        ball_angle = mp.pi * radius / 4
        slot = tensor(mp.expm(-1j * ball_angle * field), qubit_identity)
        raw = slot * bell
        measured = 1 - abs((bell.H * raw)[0]) ** 2
        check_close("Bell radial coin", measured, mp.sin(ball_angle) ** 2)
        recovered_radius = 4 * mp.asin(mp.sqrt(mp.sin(ball_angle) ** 2)) / mp.pi
        check_close("radial coin inversion", recovered_radius, radius)

        weight = mp.tanh(radius) / mp.sin(2 * ball_angle) if radius else 2 / mp.pi
        if not 0 < weight < 1:
            raise AssertionError(f"Invalid factory target at radius {radius}: {weight}")
        bell_output = carrier_marginal(phase_gate * raw)
        check_close("unknown-radius Bell polarization", bell_output, (qubit_identity - mp.sin(2 * ball_angle) * field) / 2)
        output = weight * bell_output + (1 - weight) * qubit_identity / 2
        check_close("unconditional Gibbs mixture on the ball", output, gibbs)

    angles = [-mp.pi, -mp.pi / 2, -mp.pi / 4, mp.mpf("0"), mp.pi / 6, mp.pi / 2, mp.pi]
    for direction, angle in product(directions, angles):
        average = mp.matrix(3, 1)
        for axis in axes:
            rotated = (
                mp.cos(angle) * axis
                + (1 - mp.cos(angle)) * direction * mp.fdot(direction, axis)
                + mp.sin(angle) * cross(direction, axis)
            )
            decoded = cross(axis, rotated) + axis * mp.fdot(axis, rotated)
            average += decoded / len(axes)
        check_close("attaining separable protocol", average, (2 * mp.sin(angle) / 3) * direction)

    print(f"Verified {len(directions) * len(radii)} Bell cases and {len(directions) * len(angles)} separable cases.")


if __name__ == "__main__":
    main()
