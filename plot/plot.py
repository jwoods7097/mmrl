import tensorflow as tf
import matplotlib.pyplot as plt
import pandas as pd

if __name__ == '__main__':

    # Gather data
    reward = []
    run_len = []
    log = 'logs\PPO_14\events.out.tfevents.1746855975.JOHN-LAPTOP.40200.0'
    for e in tf.compat.v1.train.summary_iterator(log):
        for v in e.summary.value:
            if v.tag == 'rollout/ep_rew_mean':
                reward.append({
                    'step': e.step,
                    'value': v.simple_value
                })
            if v.tag == 'rollout/ep_len_mean':
                run_len.append({
                    'step': e.step,
                    'value': v.simple_value
                })
    reward_df = pd.DataFrame(reward)
    run_len_df = pd.DataFrame(run_len)

    plt.figure(figsize=(4,4))    
    plt.title('Mean episode length')
    plt.xlabel('step')
    plt.ylabel('length')
    plt.grid()
    plt.tight_layout()
    plt.plot(run_len_df.step, run_len_df.value)
    plt.savefig('plot/ppo_length_2m.png')
    plt.clf()
    
    plt.figure(figsize=(4,4))
    plt.title('Mean episode reward')
    plt.xlabel('step')
    plt.ylabel('reward')
    plt.grid()
    plt.tight_layout()
    plt.plot(reward_df.step, reward_df.value)
    plt.savefig('plot/ppo_reward_2m.png')
