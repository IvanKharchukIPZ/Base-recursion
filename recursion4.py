def climb_stairs_main(kilkist_shodynok: int) -> int:
    if kilkist_shodynok == 1:
        return 1
    if kilkist_shodynok == 2:
        return 2
    return climb_stairs_main(kilkist_shodynok - 1) + climb_stairs_main(kilkist_shodynok - 2)

def climb_stairs_tail(kilkist_shodynok: int, kombinaciy_dlya_odnogo: int = 1, kombinaciy_dlya_dvoh: int = 2) -> int:
    if kilkist_shodynok == 1:
        return kombinaciy_dlya_odnogo
    if kilkist_shodynok == 2:
        return kombinaciy_dlya_dvoh
    return climb_stairs_tail(kilkist_shodynok - 1, kombinaciy_dlya_dvoh, kombinaciy_dlya_odnogo + kombinaciy_dlya_dvoh)

print(climb_stairs_main(2))
print(climb_stairs_main(3))

print(climb_stairs_tail(2))
print(climb_stairs_tail(3))