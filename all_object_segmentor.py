import hydra
from omegaconf import DictConfig

from artipoint.track.artipoint import ArtiPoint


# def get_non_hand_segments(self, segments) -> List[Tuple[int, int]]:
#         segments = self.extract_hand_segments()
#         non_hand_segments = []



#         return non_hand_segments


@hydra.main(version_base=None, config_path="configs", config_name="artipoint")
def main(cfg: DictConfig) -> None:
    runner = ArtiPoint(cfg)

    segments = runner.get_hand_segments()
    print("Hand segments:", segments)

    # segments = get_non_hand_segments(segments)
    # print("Non-hand segments:", segments)


if __name__ == "__main__":
    main()
